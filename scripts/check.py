#!/usr/bin/env python3
"""Run every check of this repository: the linters, then each scripts/ folder's tests.

New test files are found, not listed. Exit 1 when any check fails."""
import glob
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def commands(root):
    linters = [["scripts/check-skills.py"], ["scripts/check-routing.py"], ["evals/check-evals.py"]]
    folders = sorted({os.path.relpath(os.path.dirname(p), root) for pattern in ("scripts", "skills/*/scripts")
                      for p in glob.glob(os.path.join(root, pattern, "test_*.py"))})
    return linters + [["-m", "unittest", "discover", "-s", f, "-p", "test_*.py"] for f in folders]


def main():
    failed = []
    for args in commands(ROOT):
        name = " ".join(args)
        print(f"== {name}", flush=True)
        if subprocess.run([sys.executable, "-B", *args], cwd=ROOT).returncode:
            failed.append(name)
    print(f"{len(failed)} check(s) failed" + "".join(f"\n  {name}" for name in failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
