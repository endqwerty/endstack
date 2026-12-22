#!/usr/bin/env python3
"""Tell whether a verdict given on an earlier revision still covers the current one.

    same_patch.py <base> <head>                       prints the record to keep with the verdict
    same_patch.py <base> <head> --was <record>        checks the current revision against it

<base> is the branch the change merges into. The check merges the earlier patch onto the
commit the current head starts from, and the patch is the same only when that merges without
a conflict and gives exactly the current head's files, byte for byte. It then lists every file the base branch changed
since the verdict, whether or not the head was updated onto it.

Exit 0 recorded, or the same patch; 1 the patch changed (each file that differs is listed);
2 cannot tell, such as when the earlier revision is not in this clone. Needs git 2.40.
"""
import argparse
import re
import subprocess
import sys


class GitError(Exception):
    pass


def run(*args):
    return subprocess.run(["git", *args], capture_output=True)


def git(*args):
    done = run(*args)
    if done.returncode:
        raise GitError(done.stderr.decode(errors="replace").strip() or f"git {args[0]} failed")
    return done.stdout.decode(errors="replace")


def commit(name):
    try:
        return git("rev-parse", "--verify", "--end-of-options", f"{name}^{{commit}}").strip()
    except GitError as error:
        raise GitError(f"no commit {name} in this clone") from error


def files(old, new):
    return [n for n in git("diff-tree", "-r", "--name-only", "--no-renames", "--no-relative", "-z", old, new).split("\0") if n]


def replay(start, old_start, old_head):
    """(tree, conflicted files) of the old patch merged onto `start`."""
    done = run("merge-tree", "--write-tree", "--no-messages", "--name-only", "-z", f"--merge-base={old_start}", start, old_head)
    if done.returncode not in (0, 1):
        raise GitError(done.stderr.decode(errors="replace").strip() or "git merge-tree failed")
    tree, *conflicts = [n for n in done.stdout.decode(errors="replace").split("\0") if n]
    if done.returncode and not conflicts:
        raise GitError("the merge conflicts, but git names no file")
    return tree, conflicts


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("base")
    p.add_argument("head")
    p.add_argument("--was", metavar="RECORD", help="<base>..<head> printed at the verdict")
    a = p.parse_args(argv)
    try:
        base, head = commit(a.base), commit(a.head)
        start = git("merge-base", base, head).strip()
        if not files(start, head):
            raise GitError(f"{a.head} changes nothing against {a.base}")
        if not a.was:
            print(f"{base}..{head}")
            return 0
        m = re.fullmatch(r"([0-9a-f]{40,64})\.\.([0-9a-f]{40,64})", a.was)
        if not m:
            raise GitError(f"not a record: {a.was!r}; pass the printed <base>..<head> whole")
        old_base, old_head = commit(m[1]), commit(m[2])
        tree, conflicts = replay(start, git("merge-base", old_base, old_head).strip(), old_head)
        differs = sorted(set(files(tree, head)) | set(conflicts))
        moved = files(old_base, base)
    except (GitError, OSError, ValueError) as error:
        print(f"cannot tell: {error}", file=sys.stderr)
        return 2
    print("patch changed: the verdict does not cover these files" if differs
          else "same patch: the verdict stands; rerun the required checks here")
    for name in differs:
        print(f"changed: {name}")
    for name in moved:
        print(f"base changed: {name}")
    return 1 if differs else 0


if __name__ == "__main__":
    sys.exit(main())
