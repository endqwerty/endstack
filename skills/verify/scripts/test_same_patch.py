import os, subprocess, sys, tempfile, unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "same_patch.py")
ENV = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
       "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
BODY = "".join(f"line {i}\n" for i in range(40))


class SamePatchTest(unittest.TestCase):
    SAME = "same patch: the verdict stands; rerun the required checks here\n"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        self.git("init", "-q", "-b", "main")
        self.commit("start", a=BODY, other="1\n")
        self.git("checkout", "-q", "-b", "work")
        self.commit("change", a=BODY.replace("line 30", "line thirty"))
        self.record = self.run_script("main", "HEAD")[1].strip()

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.dir, env=ENV, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, message, **files):
        for name, text in files.items():
            with open(os.path.join(self.dir, name), "w") as f:
                f.write(text)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def run_script(self, *args):
        done = subprocess.run([sys.executable, "-B", SCRIPT, *args], cwd=self.dir, env=ENV, capture_output=True, text=True)
        return done.returncode, done.stdout + done.stderr

    def rebase(self, **base_files):
        self.git("checkout", "-q", "main")
        self.commit("base moves", **base_files)
        self.git("checkout", "-q", "work")
        self.git("rebase", "-q", "main")

    def test_clean_rebase_is_the_same_patch_and_names_what_the_base_changed(self):
        self.rebase(a="new first line\n" + BODY, other="2\n")
        code, out = self.run_script("main", "HEAD", "--was", self.record)
        self.assertEqual(code, 0, out)
        self.assertIn("same patch", out)
        self.assertIn("base changed: a\nbase changed: other\n", out)

    def test_whitespace_only_edit_changes_the_patch(self):
        self.commit("space", a=BODY.replace("line 30", "line  thirty"))
        code, out = self.run_script("main", "HEAD", "--was", self.record)
        self.assertEqual((code, out.splitlines()[-1]), (1, "changed: a"))

    def test_only_changed_files_are_listed(self):
        self.commit("more", tests="t\n")
        code, out = self.run_script("main", "HEAD", "--was", self.record)
        self.assertEqual(code, 1)
        self.assertIn("changed: tests", out)
        self.assertNotIn("changed: a", out)

    def test_mode_and_binary_changes_change_the_patch(self):
        os.chmod(os.path.join(self.dir, "other"), 0o755)
        self.git("commit", "-qam", "mode")
        self.assertIn("changed: other", self.run_script("main", "HEAD", "--was", self.record)[1])
        self.commit("bin", blob="\0one")
        record = self.run_script("main", "HEAD")[1].strip()
        self.commit("bin", blob="\0two")
        self.assertIn("changed: blob", self.run_script("main", "HEAD", "--was", record)[1])

    def test_the_same_edit_on_another_identical_block_is_a_change(self):
        block = "start\n" + "same\n" * 8 + "value: 1\n" + "same\n" * 8
        self.git("checkout", "-q", "main")
        self.commit("blocks", blocks=block * 4)
        self.git("checkout", "-q", "-b", "one")
        parts = block * 4
        first = parts.replace("value: 1", "value: 2", 1)
        last = parts[::-1].replace("1 :eulav", "2 :eulav", 1)[::-1]
        self.commit("first", blocks=first)
        record = self.run_script("main", "HEAD")[1].strip()
        self.commit("last", blocks=last)
        self.assertEqual(self.run_script("main", "HEAD", "--was", record)[0], 1)

    def test_a_moved_base_is_listed_even_when_the_head_is_not_updated(self):
        self.git("checkout", "-q", "main")
        self.commit("base moves", other="2\n")
        self.git("checkout", "-q", "work")
        self.assertEqual(self.run_script("main", "HEAD", "--was", self.record), (0, self.SAME + "base changed: other\n"))

    def test_a_resolved_conflict_is_a_change(self):
        self.git("checkout", "-q", "main")
        self.commit("clash", a=BODY.replace("line 30", "line XXX"))
        self.git("checkout", "-q", "work")
        self.git("reset", "-q", "--hard", "main")
        self.commit("resolved", a=BODY.replace("line 30", "line thirty XXX"))
        code, out = self.run_script("main", "HEAD", "--was", self.record)
        self.assertEqual(code, 1)
        self.assertIn("\nchanged: a\n", out)

    def test_a_conflict_without_markers_is_a_change(self):
        self.git("checkout", "-q", "main")
        self.commit("logo", logo="\0one")
        self.git("checkout", "-q", "-B", "work", "main")
        self.commit("patch", logo="\0mine", other="3\n")
        record = self.run_script("main", "HEAD")[1].strip()
        self.git("checkout", "-q", "main")
        self.commit("base logo", logo="\0theirs")
        self.git("checkout", "-q", "-B", "work", "main")
        self.commit("rebased, logo lost", other="3\n")
        code, out = self.run_script("main", "HEAD", "--was", record)
        self.assertEqual(code, 1, out)
        self.assertIn("\nchanged: logo\n", out)

    def test_lists_files_from_a_subdirectory(self):
        os.mkdir(os.path.join(self.dir, "sub"))
        self.commit("more", **{"sub/t": "t\n", "odd name\u00e9": "x"})
        done = subprocess.run([sys.executable, "-B", SCRIPT, "main", "HEAD", "--was", self.record],
                              cwd=os.path.join(self.dir, "sub"), env=ENV, capture_output=True, text=True)
        self.assertEqual(done.stdout.splitlines()[1:], ["changed: odd name\u00e9", "changed: sub/t"])

    def test_refuses_what_it_cannot_tell(self):
        for args in [("main", "main"), ("nope", "HEAD"), ("main", "HEAD", "--was", "abc"),
                     ("main", "HEAD", "--was", f"{'0' * 40}..{'1' * 40}")]:
            with self.subTest(args):
                code, out = self.run_script(*args)
                self.assertEqual(code, 2, out)
                self.assertIn("cannot tell: ", out)


if __name__ == "__main__":
    unittest.main()
