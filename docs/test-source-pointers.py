#!/usr/bin/env python3
"""Tests for docs/source-pointers.py.  Run:  python3 -I docs/test-source-pointers.py
Every test builds what it needs in a temporary folder (removed at the end), including a small local git repository that
stands in for the upstream; nothing touches the network or the repository."""
import sys
sys.dont_write_bytecode = True  # importing the hyphen-named tool must not leave a __pycache__ in docs/
import copy
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sp", os.path.join(HERE, "source-pointers.py"))
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

MD = "# § 187 Fristbeginn\n\n(1)\nErster Satz. Zweiter Satz.\n(2)\nDritter Satz.\n"
TITLE = "Bürgerliches Gesetzbuch (BGB) § 187 Fristbeginn"
TEXT = TITLE + "\n(1) Erster Satz. Zweiter Satz.\n(2) Dritter Satz.\n"


def run(*a, cwd=None, env=None):
    e = dict(os.environ)
    e.update(env or {})
    return subprocess.run(list(a), cwd=cwd, capture_output=True, text=True, env=e)


def good_pointer(commit="a" * 40, blob="b" * 40, text=TEXT):
    return {
        "schema": "commons-source-pointer/1",
        "source_id": "bgb-187",
        "title": TITLE,
        "source": {"host": "github", "repo": "owner/law", "commit": commit, "path": "bund/gesetze/bgb/0187.md", "blob": blob},
        "view": "lexifina-md/1",
        "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
        "retrieved": "2026-12-03",
        "authoritative": False,
        "licence": {"statement": "statute text is not protected", "basis": "UrhG § 5(1)"},
        "origin": {"landing_url": "https://www.gesetze-im-internet.de/bgb/__187.html", "kind": "official-site-via-mirror"},
    }


class Validate(unittest.TestCase):
    def test_good_pointer_is_accepted(self):
        self.assertEqual(sp.validate(good_pointer(), "bgb-187"), [])

    def test_no_commit_is_refused(self):
        d = good_pointer()
        del d["source"]["commit"]
        r = sp.validate(d, "bgb-187")
        self.assertTrue(any("no commit pin is refused" in x for x in r), r)

    def test_ref_alone_pins_nothing(self):
        d = good_pointer()
        del d["source"]["commit"]
        d["source"]["ref"] = "main"
        self.assertTrue(any("no commit pin is refused" in x for x in sp.validate(d, "bgb-187")))

    def test_branch_short_and_upper_case_commits_are_refused(self):
        for bad in ("main", "abc1234", "A" * 40, "a" * 39, "a" * 41):
            d = good_pointer(commit=bad)
            self.assertTrue(any("40 lowercase hex" in x for x in sp.validate(d, "bgb-187")), bad)

    def test_ref_beside_a_commit_is_allowed_and_not_the_pin(self):
        d = good_pointer()
        d["source"]["ref"] = "main"
        self.assertEqual(sp.validate(d, "bgb-187"), [])

    def test_each_required_key_is_required(self):
        for k in sp.TOP_REQUIRED:
            d = good_pointer()
            del d[k]
            self.assertTrue(sp.validate(d, "bgb-187"), k)
        for k in sp.SOURCE_REQUIRED:
            d = good_pointer()
            del d["source"][k]
            self.assertTrue(sp.validate(d, "bgb-187"), k)
        for k in sp.LICENCE_REQUIRED:
            d = good_pointer()
            del d["licence"][k]
            self.assertTrue(sp.validate(d, "bgb-187"), k)
        for k in sp.ORIGIN_REQUIRED:
            d = good_pointer()
            del d["origin"][k]
            self.assertTrue(sp.validate(d, "bgb-187"), k)

    def test_unknown_keys_and_bad_values_are_refused(self):
        d = good_pointer()
        d["comit"] = "x"
        self.assertTrue(any("unknown key" in x for x in sp.validate(d, "bgb-187")))
        for edit, word in (
            (lambda d: d.update(view="markdown"), "view"),
            (lambda d: d.update(text_sha256="x"), "text_sha256"),
            (lambda d: d.update(retrieved="3 Dec 2026"), "retrieved"),
            (lambda d: d.update(authoritative="no"), "authoritative"),
            (lambda d: d["source"].update(host="gitlab"), "host"),
            (lambda d: d["source"].update(path="../x"), "path"),
            (lambda d: d["source"].update(path="/etc/passwd"), "path"),
            (lambda d: d["source"].update(repo="not a repo"), "repo"),
            (lambda d: d["source"].update(blob="short"), "blob"),
            (lambda d: d["origin"].update(landing_url="http://x"), "landing_url"),
            (lambda d: d.update(title="two\nlines"), "title"),
            (lambda d: d.update(schema="other/1"), "schema"),
        ):
            d = good_pointer()
            edit(d)
            self.assertTrue(any(word in x for x in sp.validate(d, "bgb-187")), word)

    def test_source_id_must_be_the_files_stem(self):
        self.assertTrue(any("stem" in x for x in sp.validate(good_pointer(), "bgb-188")))

    def test_the_json_schema_file_agrees_with_the_tool(self):
        with open(os.path.join(HERE, "source-pointer.schema.json"), encoding="utf-8") as f:
            sch = json.load(f)
        self.assertEqual(set(sch["required"]), set(sp.TOP_REQUIRED))
        self.assertEqual(set(sch["properties"]), set(sp.TOP_REQUIRED) | set(sp.TOP_OPTIONAL))
        s = sch["properties"]["source"]
        self.assertEqual(set(s["required"]), set(sp.SOURCE_REQUIRED))
        self.assertEqual(set(s["properties"]), set(sp.SOURCE_REQUIRED) | set(sp.SOURCE_OPTIONAL))
        self.assertEqual(set(sch["properties"]["licence"]["required"]), set(sp.LICENCE_REQUIRED))
        self.assertEqual(set(sch["properties"]["origin"]["required"]), set(sp.ORIGIN_REQUIRED))
        self.assertEqual(set(sch["properties"]["view"]["enum"]), set(sp.VIEWS))


class Views(unittest.TestCase):
    def test_lexifina_view(self):
        self.assertEqual(sp.view_lexifina_md_1(MD, TITLE), TEXT)

    def test_heading_over_two_lines_and_indented_items(self):
        md = "# § 208 Hemmung der Verjährung bei Ansprüchen wegen\nlanger Überschrift\n\nSatz eins.\n\n  a) erstens\n  b) zweitens\n"
        self.assertEqual(sp.view_lexifina_md_1(md, "T"), "T\nSatz eins.\na) erstens\nb) zweitens\n")

    def test_marker_only_last_line_is_kept(self):
        self.assertEqual(sp.view_lexifina_md_1("# h\n\n(1)\n", "T"), "T\n(1)\n")

    def test_no_heading_is_an_error(self):
        with self.assertRaises(ValueError):
            sp.view_lexifina_md_1("no heading\n", "T")

    def test_verbatim(self):
        self.assertEqual(sp.view_verbatim("abc\n", "T"), "abc\n")


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sp-test-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        up = os.path.join(self.tmp, "owner", "law")
        os.makedirs(os.path.join(up, "bund", "gesetze", "bgb"))
        run("git", "init", "-q", ".", cwd=up)
        run("git", "config", "uploadpack.allowFilter", "true", cwd=up)
        run("git", "config", "uploadpack.allowAnySHA1InWant", "true", cwd=up)
        with open(os.path.join(up, "bund", "gesetze", "bgb", "0187.md"), "w", encoding="utf-8") as f:
            f.write(MD)
        run("git", "add", "-A", cwd=up)
        r = run("git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "one", cwd=up)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.commit = run("git", "rev-parse", "HEAD", cwd=up).stdout.strip()
        self.blob = run("git", "rev-parse", "HEAD:bund/gesetze/bgb/0187.md", cwd=up).stdout.strip()
        self.env = {"COMMONS_SOURCE_GITHUB_BASE": "file://" + self.tmp + "/"}
        self.ptrs = os.path.join(self.tmp, "pointers")
        os.makedirs(self.ptrs)
        self.cache = os.path.join(self.tmp, "cache")
        self.out = os.path.join(self.tmp, "out")

    def write_pointer(self, **kw):
        d = good_pointer(commit=self.commit, blob=self.blob, **kw)
        with open(os.path.join(self.ptrs, "bgb-187.pointer.json"), "w", encoding="utf-8") as f:
            json.dump(d, f)
        return d

    def tool(self, *a):
        return run("python3", "-I", os.path.join(HERE, "source-pointers.py"), *a, env=self.env)

    def test_fetch_and_materialise_agree_with_the_pinned_text(self):
        self.write_pointer()
        r = self.tool("check", self.ptrs)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = self.tool("fetch", self.ptrs, "--cache", self.cache)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(os.path.join(self.out, "bgb-187.txt"), encoding="utf-8") as f:
            self.assertEqual(f.read(), TEXT)

    def test_a_fetched_commit_is_recorded_so_it_is_never_probed_with_cat_file(self):
        self.write_pointer()
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        marker = os.path.join(self.cache, "owner--law", ".git", "commons-fetched-commits")
        with open(marker) as f:
            self.assertEqual(f.read().split(), [self.commit])
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        with open(marker) as f:
            self.assertEqual(f.read().split(), [self.commit])

    def test_a_wrong_blob_pin_is_found_at_fetch(self):
        d = self.write_pointer()
        d["source"]["blob"] = "c" * 40
        with open(os.path.join(self.ptrs, "bgb-187.pointer.json"), "w", encoding="utf-8") as f:
            json.dump(d, f)
        r = self.tool("fetch", self.ptrs, "--cache", self.cache)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("pinned blob", r.stdout)

    def test_a_changed_text_hash_is_found_at_materialise(self):
        d = self.write_pointer()
        d["text_sha256"] = "d" * 64
        with open(os.path.join(self.ptrs, "bgb-187.pointer.json"), "w", encoding="utf-8") as f:
            json.dump(d, f)
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("differs from the one the pointer pins", r.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.out, "bgb-187.txt")))

    def test_materialise_without_fetch_says_so(self):
        self.write_pointer()
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 1)
        self.assertIn("run fetch first", r.stdout)

    def test_a_vendored_twin_beside_a_pointer_is_refused(self):
        self.write_pointer()
        with open(os.path.join(self.ptrs, "bgb-187.txt"), "w") as f:
            f.write("x\n")
        r = self.tool("check", self.ptrs)
        self.assertEqual(r.returncode, 1)
        self.assertIn("one source, one form", r.stdout)

    def test_a_cache_inside_the_repository_is_refused(self):
        self.write_pointer()
        inside = os.path.join(sp.repo_root(), "docs", "sp-test-cache-must-not-exist")
        r = self.tool("fetch", self.ptrs, "--cache", inside)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("inside the repository", r.stdout + r.stderr)
        self.assertFalse(os.path.exists(inside))


if __name__ == "__main__":
    unittest.main(verbosity=1)
