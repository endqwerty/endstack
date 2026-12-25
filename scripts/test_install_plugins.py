import importlib.util
import json
import os
import subprocess
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "install-plugins.py")
SPEC = importlib.util.spec_from_file_location("install_plugins", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


def make_repo(path, files):
    os.makedirs(path, exist_ok=True)
    subprocess.run(["git", "init", "-q"], cwd=path, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=path, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=path, check=True)
    for rel, content in files.items():
        full = os.path.join(path, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)
    subprocess.run(["git", "add", "."], cwd=path, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "commit"], cwd=path, check=True)
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=path, text=True).strip()


def write_manifest(root, plugins):
    with open(os.path.join(root, "plugins.json"), "w", encoding="utf-8") as f:
        json.dump({"plugins": plugins}, f)


class InstallPluginsTest(unittest.TestCase):
    def test_install_idempotent_and_prunes(self):
        with tempfile.TemporaryDirectory() as tmp:
            alpha_repo = os.path.join(tmp, "alpha-src")
            alpha_rev = make_repo(
                alpha_repo,
                {
                    "skills/alpha-one/SKILL.md": "---\nname: alpha-one\ndescription: one\n---\n",
                    "agents/critic.md": "---\nname: critic\ndescription: critic\n---\n",
                },
            )
            beta_repo = os.path.join(tmp, "beta-src")
            beta_rev = make_repo(
                beta_repo,
                {"skills/beta-one/SKILL.md": "---\nname: beta-one\ndescription: two\n---\n"},
            )
            root = os.path.join(tmp, "workspace")
            os.makedirs(root)
            write_manifest(
                root,
                [
                    {"name": "alpha", "repository": alpha_repo, "revision": alpha_rev, "marketplace": "alpha", "skills": ["alpha-one"]},
                    {"name": "beta", "repository": beta_repo, "revision": beta_rev, "marketplace": "beta", "skills": ["beta-one"]},
                ],
            )

            first = MOD.install(root)
            self.assertEqual(first, {"plugins": 2, "skills": 2, "agents": 1})
            self.assertTrue(os.path.isfile(os.path.join(root, ".agents", "skills", "alpha-one", "SKILL.md")))
            self.assertTrue(os.path.isfile(os.path.join(root, ".agents", "skills", "beta-one", "SKILL.md")))
            self.assertTrue(os.path.isfile(os.path.join(root, ".agents", "agents", "critic.md")))

            second = MOD.install(root)
            self.assertEqual(second, first)

            unmanaged = os.path.join(root, ".agents", "skills", "custom")
            os.makedirs(unmanaged)
            write_manifest(
                root,
                [{"name": "alpha", "repository": alpha_repo, "revision": alpha_rev, "marketplace": "alpha", "skills": ["alpha-one"]}],
            )
            third = MOD.install(root)
            self.assertEqual(third, {"plugins": 1, "skills": 1, "agents": 1})
            self.assertFalse(os.path.lexists(os.path.join(root, ".agents", "skills", "beta-one")))
            self.assertFalse(os.path.exists(os.path.join(root, ".agents", "vendor", "beta")))
            self.assertTrue(os.path.isdir(unmanaged))

    def test_missing_skill_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "src")
            rev = make_repo(repo, {"README.md": "empty\n"})
            root = os.path.join(tmp, "workspace")
            os.makedirs(root)
            write_manifest(
                root,
                [{"name": "alpha", "repository": repo, "revision": rev, "marketplace": "alpha", "skills": ["missing-skill"]}],
            )
            with self.assertRaisesRegex(RuntimeError, "missing skills/missing-skill/SKILL.md"):
                MOD.install(root)

    def test_duplicate_agent_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            a_repo = os.path.join(tmp, "a-src")
            a_rev = make_repo(
                a_repo,
                {
                    "skills/a-skill/SKILL.md": "---\nname: a-skill\ndescription: a\n---\n",
                    "agents/shared.md": "---\nname: shared\ndescription: a\n---\n",
                },
            )
            b_repo = os.path.join(tmp, "b-src")
            b_rev = make_repo(
                b_repo,
                {
                    "skills/b-skill/SKILL.md": "---\nname: b-skill\ndescription: b\n---\n",
                    "agents/shared.md": "---\nname: shared\ndescription: b\n---\n",
                },
            )
            root = os.path.join(tmp, "workspace")
            os.makedirs(root)
            write_manifest(
                root,
                [
                    {"name": "alpha", "repository": a_repo, "revision": a_rev, "marketplace": "alpha", "skills": ["a-skill"]},
                    {"name": "beta", "repository": b_repo, "revision": b_rev, "marketplace": "beta", "skills": ["b-skill"]},
                ],
            )
            with self.assertRaisesRegex(RuntimeError, "duplicate plugin agent"):
                MOD.install(root)

    def test_refuses_unmanaged_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "src")
            rev = make_repo(repo, {"skills/alpha-one/SKILL.md": "---\nname: alpha-one\ndescription: a\n---\n"})
            root = os.path.join(tmp, "workspace")
            os.makedirs(os.path.join(root, ".agents", "skills", "alpha-one"))
            write_manifest(
                root,
                [{"name": "alpha", "repository": repo, "revision": rev, "marketplace": "alpha", "skills": ["alpha-one"]}],
            )
            with self.assertRaisesRegex(RuntimeError, "unmanaged path"):
                MOD.install(root)


if __name__ == "__main__":
    unittest.main()
