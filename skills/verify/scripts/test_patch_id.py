import os, subprocess, sys, tempfile, unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_id.py")
ENV = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
       "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
BODY = "".join(f"line {i}\n" for i in range(40))


class PatchIdTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        self.git("init", "-q", "-b", "main")
        self.commit("start", a=BODY, other="1\n")
        self.git("checkout", "-q", "-b", "work")
        self.commit("change", a=BODY.replace("line 30", "line thirty"))
        self.record = self.run_script("main")[1].strip()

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
        code, out = self.run_script("main", "--was", self.record)
        self.assertEqual(code, 0, out)
        self.assertIn("same patch", out)
        self.assertIn("base changed: a\nbase changed: other\n", out)

    def test_whitespace_only_edit_changes_the_patch(self):
        self.commit("space", a=BODY.replace("line 30", "line  thirty"))
        code, out = self.run_script("main", "--was", self.record)
        self.assertEqual((code, out.splitlines()[-1]), (1, "changed: a"))

    def test_only_changed_files_are_listed(self):
        self.commit("more", tests="t\n")
        code, out = self.run_script("main", "--was", self.record)
        self.assertEqual(code, 1)
        self.assertIn("changed: tests", out)
        self.assertNotIn("changed: a", out)

    def test_mode_and_binary_changes_change_the_patch(self):
        os.chmod(os.path.join(self.dir, "other"), 0o755)
        self.git("commit", "-qam", "mode")
        self.assertIn("changed: other", self.run_script("main", "--was", self.record)[1])
        self.commit("bin", blob="\0one")
        record = self.run_script("main")[1].strip()
        self.commit("bin", blob="\0two")
        self.assertIn("changed: blob", self.run_script("main", "--was", record)[1])

    def test_refuses_what_it_cannot_tell(self):
        for args in [("main", "main"), ("nope",), ("main", "--was", "abc"),
                     ("main", "--was", self.record[:-4] + "0000")]:
            with self.subTest(args):
                code, out = self.run_script(*args)
                self.assertEqual(code, 2, out)
                self.assertIn("cannot tell: ", out)

    def test_user_diff_settings_do_not_change_the_identity(self):
        for key, value in [("diff.noprefix", "true"), ("diff.algorithm", "histogram"), ("diff.context", "9"), ("diff.renames", "copies")]:
            self.git("config", key, value)
        self.assertEqual(self.run_script("main")[1].strip(), self.record)


if __name__ == "__main__":
    unittest.main()
