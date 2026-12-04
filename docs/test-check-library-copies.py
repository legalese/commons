#!/usr/bin/env python3
"""Tests for docs/check-library-copies.py.  Run:  python3 -I docs/test-check-library-copies.py
Each test builds a small repository in a temporary folder (removed at the end) and runs the check on it."""
import hashlib
import importlib.util
import json
import os
import shutil
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("clc", os.path.join(HERE, "check-library-copies.py"))
clc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clc)

START = "`the table starts on` MEANS YMD 2026 1 1\n"
END = "`the table ends on` MEANS YMD 2026 12 31\n"
MODULE = "-- Covers 2026-01-01 to 2026-12-31.\nIMPORT prelude\n\nGIVETH A DATE\n" + START + "\nGIVETH A DATE\n" + END


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Repo:
    def __init__(self):
        self.root = tempfile.mkdtemp(prefix="clc-test-")
        os.makedirs(os.path.join(self.root, "subjects"))

    def write(self, rel, text):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def run(self):
        f1, pinned, unpinned = clc.check_copies(self.root, False)
        f2, nprov = clc.check_provenance(self.root, False)
        return f1, f2, pinned, unpinned, nprov

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


LIB = "subjects/uk/_jurisdiction/library"
ENC = "subjects/uk/some-act/encodings/row"


def provenance(**over):
    d = {
        "module": "uk-holidays.l4",
        "official_source": {"title": "t", "url": "https://example.test/x"},
        "licence": "OGL v3.0",
        "retrieved": "2026-12-02",
        "retrieved_sha256": "a" * 64,
        "first_day": "2026-01-01",
        "last_day": "2026-12-31",
    }
    d.update(over)
    return json.dumps(d)


class T(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.addCleanup(self.r.close)
        self.r.write(f"{LIB}/uk-holidays.l4", MODULE)
        self.r.write(f"{ENC}/uk-holidays.l4", MODULE)

    def enc(self, **entry):
        e = {"original": f"{LIB}/uk-holidays.l4", "sha256": sha(MODULE)}
        e.update(entry)
        self.r.write(f"{ENC}/encoding.json", json.dumps({"copied_modules": {"uk-holidays.l4": e}}))

    def test_identical_copy_passes(self):
        self.enc()
        f1, f2, pinned, unpinned, _ = self.r.run()
        self.assertEqual((f1, f2, pinned, unpinned), ([], [], 1, 0))

    def test_copy_edited_fails(self):
        self.enc()
        self.r.write(f"{ENC}/uk-holidays.l4", MODULE + "-- edited\n")
        f1, *_ = self.r.run()
        self.assertEqual(len(f1), 1)
        self.assertIn("differs from its original", f1[0])

    def test_original_changed_fails(self):
        self.enc()
        self.r.write(f"{LIB}/uk-holidays.l4", MODULE + "-- corrected\n")
        f1, *_ = self.r.run()
        self.assertEqual(len(f1), 1)
        self.assertIn("differs from its original", f1[0])

    def test_both_changed_but_record_stale_fails(self):
        self.enc()
        new = MODULE + "-- corrected\n"
        self.r.write(f"{LIB}/uk-holidays.l4", new)
        self.r.write(f"{ENC}/uk-holidays.l4", new)
        f1, *_ = self.r.run()
        self.assertEqual(len(f1), 1)
        self.assertIn("recorded sha256", f1[0])

    def test_missing_original_and_missing_copy_fail(self):
        self.enc()
        os.remove(os.path.join(self.r.root, LIB, "uk-holidays.l4"))
        self.assertIn("the original", self.r.run()[0][0])
        self.assertIn("does not exist", self.r.run()[0][0])
        self.r.write(f"{LIB}/uk-holidays.l4", MODULE)
        self.enc()
        os.remove(os.path.join(self.r.root, ENC, "uk-holidays.l4"))
        self.assertIn("does not exist", self.r.run()[0][0])

    def test_original_that_is_not_the_library_file_fails(self):
        drifted = MODULE + "-- drifted\n"
        self.r.write(f"{ENC}/uk-holidays.l4", drifted)
        other = "subjects/uk/some-act/encodings/other"
        self.r.write(f"{other}/uk-holidays.l4", drifted)
        self.r.write(f"{LIB}/other.l4", drifted)
        self.r.write("subjects/uk/some-act/_jurisdiction/library/uk-holidays.l4", drifted)
        for original in (
            f"{ENC}/uk-holidays.l4",                                   # the copy itself
            f"{other}/uk-holidays.l4",                                 # another drifted copy
            os.path.join(self.r.root, ENC, "uk-holidays.l4"),          # an absolute path
            os.path.join(self.r.root, LIB, "uk-holidays.l4"),          # absolute, even to the library
            f"{LIB}/other.l4",                                         # a library file of another name
            f"{LIB}/../../some-act/encodings/row/uk-holidays.l4",
            f"./{LIB}/uk-holidays.l4",
            "subjects/uk/some-act/_jurisdiction/library/uk-holidays.l4",
        ):
            self.enc(original=original, sha256=sha(drifted))
            f1 = self.r.run()[0]
            self.assertEqual(len(f1), 1, original)
            self.assertIn("the original must be", f1[0])

    def test_sub_jurisdiction_library_is_accepted(self):
        lib = "subjects/us/ca/_jurisdiction/library"
        self.r.write(f"{lib}/uk-holidays.l4", MODULE)
        self.enc(original=f"{lib}/uk-holidays.l4")
        self.assertEqual(self.r.run()[0], [])

    def test_copy_that_is_the_original_fails(self):
        entry = {"original": f"{LIB}/uk-holidays.l4", "sha256": sha(MODULE)}
        self.r.write(f"{LIB}/encoding.json", json.dumps({"copied_modules": {"uk-holidays.l4": entry}}))
        self.assertIn("the copy is the original itself", self.r.run()[0][0])
        os.remove(os.path.join(self.r.root, LIB, "encoding.json"))
        self.enc()
        copy = os.path.join(self.r.root, ENC, "uk-holidays.l4")
        os.remove(copy)
        os.symlink(os.path.join(self.r.root, LIB, "uk-holidays.l4"), copy)
        self.assertIn("the copy is the original itself", self.r.run()[0][0])

    def test_original_that_is_a_link_fails(self):
        self.enc()
        orig = os.path.join(self.r.root, LIB, "uk-holidays.l4")
        os.remove(orig)
        os.symlink(os.path.join(self.r.root, ENC, "uk-holidays.l4"), orig)
        self.assertIn("symbolic link", self.r.run()[0][0])

    def test_key_given_twice_fails(self):
        good = json.dumps({"original": f"{LIB}/uk-holidays.l4", "sha256": sha(MODULE)})
        stale = json.dumps({"original": f"{LIB}/uk-holidays.l4", "sha256": "0" * 64})
        for text in (
            '{"copied_modules": {"uk-holidays.l4": %s, "uk-holidays.l4": %s}}' % (stale, good),
            '{"copied_modules": {"uk-holidays.l4": %s}, "copied_modules": {}}' % stale,
        ):
            self.r.write(f"{ENC}/encoding.json", text)
            f1 = self.r.run()[0]
            self.assertEqual(len(f1), 1, text)
            self.assertIn("given twice", f1[0])
        os.remove(os.path.join(self.r.root, ENC, "encoding.json"))
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance()[:-1] + ', "last_day": "2026-12-31"}')
        self.assertIn("given twice", self.r.run()[1][0])

    def test_provenance_naming_another_module_fails(self):
        self.r.write(f"{LIB}/other.l4", MODULE)
        for module in ("other.l4", f"../library/uk-holidays.l4", os.path.join(self.r.root, LIB, "uk-holidays.l4")):
            self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(module=module))
            f2 = self.r.run()[1]
            self.assertEqual(len(f2), 1, module)
            self.assertIn("module must be uk-holidays.l4", f2[0])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance())
        mod = os.path.join(self.r.root, LIB, "uk-holidays.l4")
        os.remove(mod)
        os.symlink(os.path.join(self.r.root, LIB, "other.l4"), mod)
        self.assertIn("is a symbolic link", self.r.run()[1][0])

    def test_bad_checksum_form_fails(self):
        self.enc(sha256="XYZ")
        self.assertIn("64 lowercase hex", self.r.run()[0][0])

    def test_plain_path_entries_are_counted_not_failed(self):
        self.r.write(f"{ENC}/encoding.json", json.dumps({"copied_modules": {"a.l4": "../x/a.l4"}}))
        f1, f2, pinned, unpinned, _ = self.r.run()
        self.assertEqual((f1, f2, pinned, unpinned), ([], [], 0, 1))

    def test_list_form_is_ignored(self):
        self.r.write(f"{ENC}/encoding.json", json.dumps({"copied_modules": ["a.l4"]}))
        self.assertEqual(self.r.run()[:2], ([], []))

    def test_provenance_ok_and_failures(self):
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance())
        self.assertEqual(self.r.run()[1], [])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(last_day="2027-01-01"))
        self.assertIn("but last_day here is 2027-01-01", self.r.run()[1][0])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(first_day="2025-01-01"))
        self.assertIn("but first_day here is 2025-01-01", self.r.run()[1][0])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(licence=""))
        self.assertIn("missing licence", self.r.run()[1][0])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(first_day="2026-12-31", last_day="2026-01-01"))
        self.assertTrue(any("after last_day" in x for x in self.r.run()[1]))
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(retrieved_sha256="short"))
        self.assertTrue(any("retrieved_sha256" in x for x in self.r.run()[1]))
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(retrieved_sha256=["a" * 64, "b" * 64]))
        self.assertEqual(self.r.run()[1], [])
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance(retrieved_sha256={"2025": "a" * 64, "2026": "zz"}))
        self.assertTrue(any("retrieved_sha256" in x for x in self.r.run()[1]))
        os.remove(os.path.join(self.r.root, LIB, "uk-holidays.PROVENANCE.json"))
        self.r.write(f"{LIB}/gone.PROVENANCE.json", provenance(module="gone.l4"))
        self.assertIn("is not beside it", self.r.run()[1][0])

    def test_provenance_that_is_not_an_object_is_a_finding(self):
        for text in ('[{"module": "uk-holidays.l4"}]', "[]", '"text"', "3", "null"):
            self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", text)
            f2 = self.r.run()[1]
            self.assertEqual(len(f2), 1, text)
            self.assertIn("must be a JSON object", f2[0])

    def test_key_with_a_path_in_it_is_rejected(self):
        entry = {"original": f"{LIB}/uk-holidays.l4", "sha256": sha(MODULE)}
        for key in ("../row/uk-holidays.l4", "sub/uk-holidays.l4", "sub\\uk-holidays.l4", "..", "/etc/hosts"):
            self.r.write(f"{ENC}/encoding.json", json.dumps({"copied_modules": {key: entry}}))
            f1 = self.r.run()[0]
            self.assertEqual(len(f1), 1, key)
            self.assertIn("bare file name", f1[0])

    def window(self, module):
        self.r.write(f"{LIB}/uk-holidays.l4", module)
        self.r.write(f"{LIB}/uk-holidays.PROVENANCE.json", provenance())
        return self.r.run()[1]

    def test_window_moved_in_code_only_fails(self):
        # The header comment, an annotation and a message still say 2026-12-31.
        mentions = '@desc up to 2026-12-31\n`the message` MEANS "covers 2026-01-01 to 2026-12-31"\n'
        for new_end in ("2027 12 31", "2026 12 30", "2027 1 1"):
            f2 = self.window(MODULE.replace("2026 12 31", new_end) + mentions)
            self.assertEqual(len(f2), 1, new_end)
            self.assertIn("but last_day here is 2026-12-31", f2[0])
        f2 = self.window(MODULE.replace("2026 1 1\n", "2026 1 2\n"))
        self.assertIn("but first_day here is 2026-01-01", f2[0])

    def test_window_only_in_comments_or_strings_does_not_count(self):
        head = "IMPORT prelude\n" + START
        for hidden in (
            "-- " + END,
            "// " + END,
            "{-\n" + END + "-}\n",
            "/*\n" + END + "*/\n",
            "{- outer {- inner -}\n" + END + "-}\n",
            '`a note` MEANS "\n' + END + '"\n',
            "<<\n" + END + ">>\n",
            "[\n" + END + "]\n",
            "<<a \\> mark\n" + END + ">>\n",
            "[a \\] mark\n" + END + "]\n",
            # `\^\` is one control character, so the quote after it closes the string.
            '`x` MEANS "\\^\\"\n`y` MEANS "\n' + END + '"\n',
            # L4 ends a comment at a line feed; a bare carriage return stays inside it.
            "-- old line ending\r" + END,
        ):
            f2 = self.window(head + hidden)
            self.assertEqual(len(f2), 1, hidden)
            self.assertIn("exactly once", f2[0])
            self.assertIn("(found 0)", f2[0])

    def test_a_module_with_crlf_line_endings_is_read(self):
        self.assertEqual(self.window(("IMPORT prelude\n" + START + END).replace("\n", "\r\n")), [])

    def test_comment_marks_inside_strings_and_names_do_not_hide_the_window(self):
        before = '`a -- [ << b` MEANS "see https://example.test/ {- [ << @desc \\" -- "\n'
        self.assertEqual(self.window("IMPORT prelude\n" + before + START + END), [])

    def test_window_definition_that_goes_on_fails(self):
        end = "`the table ends on` MEANS YMD 2026 12 31"
        for tail in (
            " PLUS 366\n",
            "\n    PLUS 366\n",
            "\n\n-- why\n\n  PLUS 366\n",
            "\n\tPLUS 366\n",
            " {-\n-}PLUS 366\n",
            "\n{- why -}PLUS 366\n",
            "\n    WHERE\n        x MEANS 1\n",
            "\n<<a ref>>\n    PLUS 366\n",
            "\n[a note]\n    PLUS 366\n",
            "\n<<a ref>>    PLUS 366\n",
            "\n<<a\nref \\> > more>>    PLUS 366\n",
            "\n[a\n\\] note]    PLUS 366\n",
            "\n    @nonassertable PLUS 366\n",
        ):
            f2 = self.window("IMPORT prelude\n" + START + end + tail)
            self.assertEqual(len(f2), 1, repr(tail))
            self.assertIn("(found 0)", f2[0])
        for tail in ("\n", "", "\n\n    -- an indented remark\n\nGIVETH A DATE\n", "\n    @desc a note\n",
                     "\n    <<an indented ref>>\n\nGIVETH A DATE\n", "\n[a note]\n\nGIVETH A DATE\n", "\n    @nonassertablex PLUS 366\n"):
            self.assertEqual(self.window("IMPORT prelude\n" + START + end + tail), [], repr(tail))
        self.assertEqual(self.window("IMPORT prelude\n" + START + "`the table ends on` MEANS\n    YMD 2026 12 31\n\nGIVETH A DATE\n"), [])

    def test_two_window_definitions_fail(self):
        f2 = self.window(MODULE + "`the other table ends on` MEANS YMD 2027 12 31\n")
        self.assertEqual(len(f2), 1)
        self.assertIn("(found 2)", f2[0])

    def test_provenance_outside_a_library_folder_is_not_read(self):
        self.r.write("subjects/uk/elsewhere/x.PROVENANCE.json", "{}")
        self.assertEqual(self.r.run()[4], 0)


if __name__ == "__main__":
    unittest.main(verbosity=1)
