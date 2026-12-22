#!/usr/bin/env python3
"""Record what a verdict covers, and tell whether a later revision is the same patch.

    patch_id.py <base> [head]                          prints the record to keep with the verdict
    patch_id.py <base> [head] --was <record>           compares with an earlier record's `verdict=...`

The identity covers the diff from the merge base to the head. It ignores line offsets and
commit metadata, so a clean rebase keeps it, and keeps every byte of the changed and
context lines, whitespace included.

Exit 0 recorded, or the same patch; 1 the patch changed (each changed file is listed);
2 cannot tell. Same patch also lists the files the base changed in between.
"""
import argparse
import re
import subprocess
import sys

DIFF = ["diff-tree", "-r", "-p", "--full-index", "--binary", "--no-renames", "--no-ext-diff", "--no-textconv",
        "--no-color", "--diff-algorithm=myers", "-U3", "--src-prefix=a/", "--dst-prefix=b/"]


class GitError(Exception):
    pass


def git(*args, stdin=None):
    done = subprocess.run(["git", *args], input=stdin, capture_output=True)
    if done.returncode:
        raise GitError(done.stderr.decode(errors="replace").strip() or f"git {args[0]} failed")
    return done.stdout


def commit(name):
    return git("rev-parse", "--verify", "--quiet", "--end-of-options", f"{name}^{{commit}}").decode().strip()


def identity(start, head, *paths):
    patch = git(*DIFF, start, head, "--", *paths)
    out = git("patch-id", "--verbatim", stdin=patch).decode().split()
    return out[0] if out else "empty"


def files(start, head):
    names = git("diff-tree", "-r", "--name-only", "--no-renames", "-z", start, head)
    return [n.decode(errors="surrogateescape") for n in names.split(b"\0") if n]


def merge_base(base, head):
    return git("merge-base", base, head).decode().strip()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("base")
    p.add_argument("head", nargs="?", default="HEAD")
    p.add_argument("--was", metavar="RECORD", help="verdict=<base>..<head>:<patch> from the earlier run")
    a = p.parse_args(argv)
    try:
        base, head = commit(a.base), commit(a.head)
        start = merge_base(base, head)
        patch = identity(start, head)
        record = f"verdict={base}..{head}:{patch}"
        if patch == "empty":
            raise GitError(f"{a.head} changes nothing against {a.base}")
        if not a.was:
            print(record)
            return 0
        m = re.fullmatch(r"(?:verdict=)?([0-9a-f]{40,64})\.\.([0-9a-f]{40,64}):([0-9a-f]{40,64})", a.was)
        if not m:
            raise GitError(f"not a record: {a.was!r}; pass the verdict=... line whole")
        old_base, old_head = commit(m[1]), commit(m[2])
        old_start = merge_base(old_base, old_head)
        if identity(old_start, old_head) != m[3]:
            raise GitError("the earlier record does not match its own revisions; get a fresh verdict")
        print(record)
        if patch == m[3]:
            print("same patch: the verdict stands; rerun the required checks here")
            for name in files(old_start, start):
                print(f"base changed: {name}")
            return 0
        names = sorted(set(files(old_start, old_head)) | set(files(start, head)))
        print("patch changed: the verdict does not cover these files")
        for name in names:
            if identity(old_start, old_head, f":(literal){name}") != identity(start, head, f":(literal){name}"):
                print(f"changed: {name}")
        return 1
    except (GitError, OSError) as error:
        print(f"cannot tell: {error or 'unknown revision'}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
