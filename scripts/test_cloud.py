import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class CloudSetup(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name)
        self.home = self.workspace / "codex"
        self.skills = self.home / "skills"
        self.rules = self.workspace / "AGENTS.md"

    def install(self):
        return subprocess.run(["sh", Path(__file__).resolve().with_name("setup-cloud.sh")],
                              cwd=self.workspace, env=dict(os.environ, CODEX_HOME=str(self.home)),
                              capture_output=True, text=True)

    def test_install_and_retry(self):
        for _ in range(2):
            result = self.install()
            self.assertEqual(result.returncode, 0, result.stderr)
            root = Path(__file__).resolve().parents[1]
            expected = {p.parent for p in (root / "skills").glob("*/SKILL.md")}
            self.assertEqual({p.resolve() for p in self.skills.iterdir()}, expected)
            self.assertIn(str(root / "ROUTING.md"), self.rules.read_text())
            (self.skills / "build").unlink()

    def test_preserve_existing_files(self):
        self.rules.write_text("local")
        self.skills.mkdir(parents=True)
        build = self.skills / "build"
        build.mkdir()
        self.assertNotEqual(self.install().returncode, 0)
        self.assertEqual(list(build.iterdir()), [])
        build.rmdir()
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual(self.rules.read_text(), "local")
