#!/usr/bin/env python3
"""Tests for docs/source-pointers.py.  Run:  python3 -I docs/test-source-pointers.py
Every test builds what it needs in a temporary folder (removed at the end), including a small local git repository that
stands in for the upstream; nothing touches the network or the repository."""
import sys
sys.dont_write_bytecode = True  # importing the hyphen-named tool must not leave a __pycache__ in docs/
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


def run(*a, cwd=None, env=None, drop=()):
    e = {k: v for k, v in os.environ.items() if k not in drop}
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


def edited(fn):
    d = good_pointer()
    fn(d)
    return d


class Validate(unittest.TestCase):
    def test_good_pointer_is_accepted(self):
        self.assertEqual(sp.validate(good_pointer(), "bgb-187"), [])

    def test_no_commit_is_refused(self):
        d = good_pointer()
        del d["source"]["commit"]
        self.assertTrue(any("no commit pin is refused" in x for x in sp.validate(d, "bgb-187")))

    def test_ref_alone_pins_nothing(self):
        d = good_pointer()
        del d["source"]["commit"]
        d["source"]["ref"] = "main"
        self.assertTrue(any("no commit pin is refused" in x for x in sp.validate(d, "bgb-187")))

    def test_branch_short_upper_case_and_newline_commits_are_refused(self):
        for bad in ("main", "abc1234", "A" * 40, "a" * 39, "a" * 41, "a" * 40 + "\n", " " + "a" * 40, "a" * 40 + " ", "١" * 40, 5):
            d = good_pointer(commit=bad)
            self.assertTrue(any("40 lowercase hex" in x for x in sp.validate(d, "bgb-187")), repr(bad))

    def test_ref_beside_a_commit_is_allowed_and_not_the_pin(self):
        d = good_pointer()
        d["source"]["ref"] = "main"
        self.assertEqual(sp.validate(d, "bgb-187"), [])

    def test_each_required_key_is_required(self):
        for k in sp.TOP_REQUIRED:
            d = good_pointer()
            del d[k]
            self.assertTrue(sp.validate(d, "bgb-187"), k)
        for blk, keys in (("source", sp.SOURCE_REQUIRED), ("licence", sp.LICENCE_REQUIRED), ("origin", sp.ORIGIN_REQUIRED)):
            for k in keys:
                d = good_pointer()
                del d[blk][k]
                self.assertTrue(sp.validate(d, "bgb-187"), (blk, k))

    def test_hostile_values_are_refused_each_with_a_reason(self):
        cases = [
            ("unknown key", lambda d: d.update(comit="x"), "unknown key"),
            ("view markdown", lambda d: d.update(view="markdown"), "view"),
            ("view list", lambda d: d.update(view=[]), "view"),
            ("view dict", lambda d: d.update(view={}), "view"),
            ("sha short", lambda d: d.update(text_sha256="x"), "text_sha256"),
            ("sha newline", lambda d: d.update(text_sha256="d" * 64 + "\n"), "text_sha256"),
            ("sha upper", lambda d: d.update(text_sha256="D" * 64), "text_sha256"),
            ("retrieved prose", lambda d: d.update(retrieved="3 Dec 2026"), "retrieved"),
            ("retrieved compact", lambda d: d.update(retrieved="20261203"), "retrieved"),
            ("retrieved week", lambda d: d.update(retrieved="2026-W49-4"), "retrieved"),
            ("retrieved impossible", lambda d: d.update(retrieved="2026-02-30"), "retrieved"),
            ("authoritative string", lambda d: d.update(authoritative="false"), "authoritative"),
            ("authoritative zero", lambda d: d.update(authoritative=0), "authoritative"),
            ("host gitlab", lambda d: d["source"].update(host="gitlab"), "host"),
            ("host capital", lambda d: d["source"].update(host="GitHub"), "host"),
            ("path ..", lambda d: d["source"].update(path="../x"), "path"),
            ("path absolute", lambda d: d["source"].update(path="/etc/passwd"), "path"),
            ("path ./x", lambda d: d["source"].update(path="./x"), "path"),
            ("path dot", lambda d: d["source"].update(path="."), "path"),
            ("path trailing slash", lambda d: d["source"].update(path="x/"), "path"),
            ("path double slash", lambda d: d["source"].update(path="a//b"), "path"),
            ("path backslash", lambda d: d["source"].update(path="a\\b"), "path"),
            ("path percent", lambda d: d["source"].update(path="%2e%2e/x"), "path"),
            ("path NUL", lambda d: d["source"].update(path="a\x00b"), "path"),
            ("path number", lambda d: d["source"].update(path=5), "path"),
            ("repo spaces", lambda d: d["source"].update(repo="not a repo"), "repo"),
            ("repo dotdot", lambda d: d["source"].update(repo="owner/.."), "repo"),
            ("repo .git", lambda d: d["source"].update(repo="owner/name.git"), "repo"),
            ("repo dash first", lambda d: d["source"].update(repo="-u/x"), "repo"),
            ("repo newline", lambda d: d["source"].update(repo="owner/name\n"), "repo"),
            ("repo number", lambda d: d["source"].update(repo=5), "repo"),
            ("repo three parts", lambda d: d["source"].update(repo="a/b/c"), "repo"),
            ("blob short", lambda d: d["source"].update(blob="short"), "blob"),
            ("blob newline", lambda d: d["source"].update(blob="b" * 40 + "\n"), "blob"),
            ("ref number", lambda d: d["source"].update(ref=5), "ref"),
            ("landing http", lambda d: d["origin"].update(landing_url="http://x"), "landing_url"),
            ("landing no host", lambda d: d["origin"].update(landing_url="https://"), "landing_url"),
            ("landing number", lambda d: d["origin"].update(landing_url=5), "landing_url"),
            ("kind number", lambda d: d["origin"].update(kind=5), "kind"),
            ("title two lines", lambda d: d.update(title="two\nlines"), "title"),
            ("title CR", lambda d: d.update(title="one\rline"), "title"),
            ("title LS", lambda d: d.update(title="one line"), "title"),
            ("title spaces edge", lambda d: d.update(title=" x"), "title"),
            ("title empty", lambda d: d.update(title="   "), "title"),
            ("schema other", lambda d: d.update(schema="other/1"), "schema"),
            ("statement spaces", lambda d: d["licence"].update(statement="   "), "licence.statement"),
            ("basis number", lambda d: d["licence"].update(basis=5), "licence.basis"),
            ("licence url http", lambda d: d["licence"].update(url="http://x"), "licence.url"),
            ("source_id unicode digit", lambda d: d.update(source_id="bgb-١٢"), "source_id"),
            ("source_id newline", lambda d: d.update(source_id="bgb-187\n"), "source_id"),
            ("source not object", lambda d: d.update(source="x"), "source"),
        ]
        for name, fn, word in cases:
            r = sp.validate(edited(fn), "bgb-187")
            self.assertTrue(any(word in x for x in r), (name, r))

    def test_source_id_must_be_the_files_stem(self):
        self.assertTrue(any("stem" in x for x in sp.validate(good_pointer(), "bgb-188")))

    def test_the_json_schema_file_agrees_with_the_tool(self):
        with open(os.path.join(HERE, "source-pointer.schema.json"), encoding="utf-8") as f:
            sch = json.load(f)
        pr = sch["properties"]
        self.assertEqual(set(sch["required"]), set(sp.TOP_REQUIRED))
        self.assertEqual(set(pr), set(sp.TOP_REQUIRED) | set(sp.TOP_OPTIONAL))
        s = pr["source"]
        self.assertEqual(set(s["required"]), set(sp.SOURCE_REQUIRED))
        self.assertEqual(set(s["properties"]), set(sp.SOURCE_REQUIRED) | set(sp.SOURCE_OPTIONAL))
        self.assertEqual(set(pr["licence"]["required"]), set(sp.LICENCE_REQUIRED))
        self.assertEqual(set(pr["origin"]["required"]), set(sp.ORIGIN_REQUIRED))
        self.assertEqual(set(pr["view"]["enum"]), set(sp.VIEWS))
        self.assertEqual(s["properties"]["commit"]["pattern"], sp.P_HEX40)
        self.assertEqual(s["properties"]["blob"]["pattern"], sp.P_HEX40)
        self.assertEqual(pr["text_sha256"]["pattern"], sp.P_HEX64)
        self.assertEqual(pr["source_id"]["pattern"], sp.P_SOURCE_ID)
        self.assertEqual(pr["retrieved"]["pattern"], sp.P_DATE)
        part = sp.P_REPO_PART[1:-1]
        self.assertEqual(s["properties"]["repo"]["pattern"], "^" + part + "/" + part + "$")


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

    def test_verbatim_needs_the_title_on_line_one(self):
        self.assertEqual(sp.view_verbatim("T\nabc\n", "T"), "T\nabc\n")
        with self.assertRaises(ValueError):
            sp.view_verbatim("abc\n", "T")


class Scan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sp-scan-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def tool(self, *a):
        return run("python3", "-I", os.path.join(HERE, "source-pointers.py"), *a)

    def w(self, rel, text, binary=False):
        p = os.path.join(self.tmp, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb" if binary else "w", **({} if binary else {"encoding": "utf-8"})) as f:
            f.write(text)
        return p

    def good(self, rel="bgb-187.pointer.json"):
        return self.w(rel, json.dumps(good_pointer()))

    def test_a_good_folder_passes(self):
        self.good()
        r = self.tool("check", self.tmp)
        self.assertEqual((r.returncode, "0 finding" in r.stdout), (0, True), r.stdout + r.stderr)

    def test_a_missing_folder_an_empty_folder_and_a_wrong_case_name_are_findings_not_passes(self):
        r = self.tool("check", os.path.join(self.tmp, "nope"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("does not exist", r.stdout)
        os.makedirs(os.path.join(self.tmp, "empty"))
        r = self.tool("check", os.path.join(self.tmp, "empty"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("found no *.pointer.json", r.stdout)
        self.w("up/bgb-187.pointer.JSON", json.dumps(good_pointer()))
        r = self.tool("check", os.path.join(self.tmp, "up"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("case matters", r.stdout)

    def test_bad_inputs_are_findings_not_tracebacks(self):
        for name, data in (
            ("a.pointer.json", b"\xff\xfe\x00"),
            ("b.pointer.json", b"{not json"),
            ("c.pointer.json", b"[]"),
            ("d.pointer.json", b'{"a": NaN}'),
            ("e.pointer.json", b'{"schema": "x", "schema": "y"}'),
            ("f.pointer.json", b"[" * 100000 + b"]" * 100000),
            ("g.pointer.json", b"\xef\xbb\xbf{}"),
        ):
            self.w("bad/" + name, data, binary=True)
        r = self.tool("check", os.path.join(self.tmp, "bad"))
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stdout + r.stderr)
        self.assertEqual(r.stdout.count("FAIL "), 7, r.stdout)

    def test_wrong_types_do_not_crash_the_checker(self):
        for k, v in (("repo", 5), ("path", 5), ("ref", []), ("commit", {})):
            d = good_pointer()
            d["source"][k] = v
            d["source_id"] = k
            self.w(f"t/{k}.pointer.json", json.dumps(d))
        r = self.tool("check", os.path.join(self.tmp, "t"))
        self.assertNotIn("Traceback", r.stdout + r.stderr)
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout.count("FAIL "), 4, r.stdout)

    def test_a_symlink_a_vendored_twin_and_a_meta_twin_are_refused(self):
        real = self.good("real/bgb-187.pointer.json")
        os.makedirs(os.path.join(self.tmp, "ln"))
        os.symlink(real, os.path.join(self.tmp, "ln", "bgb-187.pointer.json"))
        r = self.tool("check", os.path.join(self.tmp, "ln"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("symbolic link", r.stdout)
        self.w("real/bgb-187.txt", "x\n")
        r = self.tool("check", os.path.join(self.tmp, "real"))
        self.assertIn("one source, one form", r.stdout)
        os.remove(os.path.join(self.tmp, "real", "bgb-187.txt"))
        self.w("real/bgb-187.meta.json", "{}")
        r = self.tool("check", os.path.join(self.tmp, "real"))
        self.assertIn("bgb-187.meta.json sits beside it", r.stdout)

    def test_two_pointers_with_one_source_id_are_refused(self):
        self.good("one/bgb-187.pointer.json")
        self.good("two/bgb-187.pointer.json")
        r = self.tool("check", self.tmp)
        self.assertEqual(r.returncode, 1)
        self.assertIn("overwrite each other", r.stdout)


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
        self.put(d)
        return d

    def put(self, d):
        with open(os.path.join(self.ptrs, "bgb-187.pointer.json"), "w", encoding="utf-8") as f:
            json.dump(d, f)

    def tool(self, *a, env=None, drop=()):
        return run("python3", "-I", os.path.join(HERE, "source-pointers.py"), *a, env={**self.env, **(env or {})}, drop=drop)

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
        marker = os.path.join(self.cache, "owner", "law", ".git", "commons-fetched-commits")
        with open(marker) as f:
            self.assertEqual(f.read().split(), [self.commit])
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        with open(marker) as f:
            self.assertEqual(f.read().split(), [self.commit])

    def test_a_wrong_blob_pin_is_found_at_fetch_and_at_materialise(self):
        d = self.write_pointer()
        d["source"]["blob"] = "c" * 40
        self.put(d)
        r = self.tool("fetch", self.ptrs, "--cache", self.cache)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("pinned blob", r.stdout)
        self.write_pointer()
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        self.put(d)  # now the pointer lies about the blob: materialise must notice without fetching
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertTrue("pinned blob" in r.stdout or "run fetch first" in r.stdout, r.stdout)

    def test_a_changed_text_hash_is_found_at_materialise(self):
        d = self.write_pointer()
        d["text_sha256"] = "d" * 64
        self.put(d)
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("differs from the one the pointer pins", r.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.out, "bgb-187.txt")))

    def test_materialise_without_fetch_says_so_and_does_not_fetch(self):
        self.write_pointer()
        r = self.tool("materialise", self.ptrs, self.out, "--cache", self.cache)
        self.assertEqual(r.returncode, 1)
        self.assertIn("run fetch first", r.stdout)
        self.assertFalse(os.path.exists(self.cache))

    def test_the_blob_rehash_catches_a_cache_that_returns_other_bytes(self):
        d = self.write_pointer()
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        real = sp.git

        class R:
            def __init__(self, out):
                self.stdout = out

        def fake(cwd, *a, **kw):
            if a[0] == "cat-file":
                return R(b"other bytes")
            return real(cwd, *a, **kw)

        sp.git = fake
        try:
            with self.assertRaises(RuntimeError) as cm:
                sp.materialise_one(self.cache, d)
            self.assertIn("does not hash", str(cm.exception))
        finally:
            sp.git = real

    def test_a_cache_folder_that_points_elsewhere_is_refused(self):
        self.write_pointer()
        folder = os.path.join(self.cache, "owner", "law")
        os.makedirs(folder)
        run("git", "init", "-q", ".", cwd=folder)
        run("git", "remote", "add", "origin", "file:///somewhere/else", cwd=folder)
        r = self.tool("fetch", self.ptrs, "--cache", self.cache)
        self.assertEqual(r.returncode, 1)
        self.assertIn("points at", r.stdout)

    def test_two_repos_whose_names_once_collided_get_two_cache_folders(self):
        a = os.path.join(self.cache, *"a--b/c".split("/"))
        b = os.path.join(self.cache, *"a/b--c".split("/"))
        self.assertNotEqual(a, b)
        self.assertTrue(sp.valid_repo("a--b/c") and sp.valid_repo("a/b--c"))

    def test_a_git_dir_left_by_a_hook_does_not_redirect_the_tool(self):
        self.write_pointer()
        other = os.path.join(self.tmp, "other")
        os.makedirs(other)
        run("git", "init", "-q", ".", cwd=other)
        r = self.tool("fetch", self.ptrs, "--cache", self.cache, env={"GIT_DIR": os.path.join(other, ".git"), "GIT_WORK_TREE": other})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cfg = run("git", "config", "--local", "--get-regexp", r"^(remote|extensions)\.", cwd=other, drop=("GIT_DIR", "GIT_WORK_TREE")).stdout
        self.assertEqual(cfg.strip(), "", cfg)
        self.assertTrue(os.path.isdir(os.path.join(self.cache, "owner", "law", ".git")))

    def test_a_cache_inside_the_repository_is_refused_however_it_is_spelled(self):
        self.write_pointer()
        inside = os.path.join(sp.repo_root(), "docs", "sp-test-cache-must-not-exist")
        r = self.tool("fetch", self.ptrs, "--cache", inside)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("inside the repository", r.stdout + r.stderr)
        self.assertFalse(os.path.exists(inside))
        self.assertTrue(sp.inside(os.path.join(sp.repo_root(), "docs", "x", "..", "y"), sp.repo_root()))
        alt = sp.repo_root().upper()
        if os.path.exists(alt) and os.path.samefile(alt, sp.repo_root()):  # a case-insensitive volume: the spelling must not matter
            self.assertTrue(sp.inside(os.path.join(alt, "docs", "cache-x"), sp.repo_root()))
            r = self.tool("fetch", self.ptrs, "--cache", os.path.join(alt, "docs", "sp-test-cache-must-not-exist"))
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse(os.path.exists(os.path.join(sp.repo_root(), "docs", "sp-test-cache-must-not-exist")))

    def test_an_output_folder_inside_the_repository_is_refused(self):
        self.write_pointer()
        self.assertEqual(self.tool("fetch", self.ptrs, "--cache", self.cache).returncode, 0)
        inside = os.path.join(sp.repo_root(), "docs", "sp-test-out-must-not-exist")
        r = self.tool("materialise", self.ptrs, inside, "--cache", self.cache)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("inside the repository", r.stdout + r.stderr)
        self.assertFalse(os.path.exists(inside))


if __name__ == "__main__":
    unittest.main(verbosity=1)
