#!/usr/bin/env python3
"""Decide whether a GitHub pull request may land. Read-only.

    ready_pr.py <url | owner/repo#N | N> --head <sha> [--base-checked <sha>] [--allow-behind] [--no-checks]

--head is the revision the independent verdict covers. The pull request is ready when:
  - it is open, not a draft, and its head is still --head
  - the host reports it mergeable and does not block the merge, with no review
    outstanding or changes requested
  - every required check passed; with no check marked required, every reported check
    passed. No reported check is a gap unless --no-checks says the project has none
  - every review thread is resolved, or ends in a reply by its author or you
  - the base has no commit the head lacks. After running the checks on the two combined,
    pass --base-checked <base sha>. --allow-behind, for readiness rather than landing,
    accepts base commits that touch none of the pull request's files

It never reads the verdict, or judges plain comments and review bodies: it counts those
for you to read. Anything it cannot read in full is a gap, never a pass. Two limits: where
no check is marked required, it cannot know of a check that has yet to report, and when you
and the user share a login, the user's follow-up in a thread looks like your reply.

Exit 0 ready, 1 a gap to fix or report, 4 only waiting (checks or mergeability), 2 cannot tell.
"""
import argparse
import json
import re
import subprocess
import sys

PASSED = {"SUCCESS", "NEUTRAL", "SKIPPED"}
ALLOWS_MERGE = {"CLEAN", "HAS_HOOKS", "UNSTABLE"}  # UNSTABLE: only checks that are not required are unfinished or failed
READY, GAP, CANNOT_TELL, WAITING = 0, 1, 2, 4
COMPARE_FILE_LIMIT = 300  # the host lists at most this many files per comparison
QUERY = """query($owner:String!,$repo:String!,$n:Int!){viewer{login} repository(owner:$owner,name:$repo){
pullRequest(number:$n){url state isDraft headRefOid mergeable mergeStateStatus reviewDecision author{login}
comments{totalCount} reviews(first:100){totalCount nodes{body}}
baseRef{target{oid}}
reviewThreads(first:100){pageInfo{hasNextPage} nodes{isResolved path comments(last:1){totalCount nodes{author{login} url}}}}
commits(last:1){nodes{commit{statusCheckRollup{contexts(first:100){pageInfo{hasNextPage} nodes{__typename
... on CheckRun{name status conclusion isRequired(pullRequestNumber:$n)}
... on StatusContext{context state isRequired(pullRequestNumber:$n)}}}}}}}}}}"""


class Unreadable(Exception):
    pass


def gh(*args):
    try:
        done = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as error:
        raise Unreadable(f"cannot run gh: {error}") from error
    if done.returncode:
        raise Unreadable(done.stderr.strip() or f"gh {args[0]} failed")
    return done.stdout


def parse_ref(text, run=gh):
    """(host, owner, repo, number)"""
    m = re.match(r"^https?://([^/\s]+)/([^/\s]+)/([^/\s]+)/pull/(\d+)(?:[/?#].*)?$", text)
    if m:
        return m[1], m[2], m[3], int(m[4])
    m = re.match(r"^([\w.-]+)/([\w.-]+)#(\d+)$", text)
    if m:
        return "github.com", m[1], m[2], int(m[3])
    m = re.match(r"^#?(\d+)$", text)
    if m:
        url = json.loads(run("repo", "view", "--json", "url"))["url"]
        return parse_ref(f"{url}/pull/{m[1]}")
    raise Unreadable(f"not a pull request: {text!r}; give a URL, owner/repo#N or a number")


def fetch(ref, run=gh):
    """(pull request, viewer login, comparison of the head with the current base,
    comparison of the current base with the head)"""
    host, owner, repo, number = ref
    data = json.loads(run("api", "graphql", "--hostname", host, "-f", f"query={QUERY}", "-f", f"owner={owner}",
                          "-f", f"repo={repo}", "-F", f"n={number}"))["data"]
    pr = (data["repository"] or {}).get("pullRequest")
    if not pr:
        raise Unreadable(f"no pull request {owner}/{repo}#{number}, or no access to it")
    if pr["state"] != "OPEN" or not pr["baseRef"]:
        return pr, data["viewer"]["login"], None, None
    head, base = pr["headRefOid"], pr["baseRef"]["target"]["oid"]

    def compare(a, b):
        return json.loads(run("api", "--hostname", host, f"repos/{owner}/{repo}/compare/{a}...{b}"))
    return pr, data["viewer"]["login"], compare(head, base), compare(base, head)


def touched(comparison):
    files = comparison["files"]
    return {name for f in files for name in (f["filename"], f.get("previous_filename")) if name}, \
        len(files) >= COMPARE_FILE_LIMIT


def judge(pr, viewer, moved, own, head, base_checked=None, allow_behind=False, no_checks=False):
    """(gaps, waits, notes)"""
    if pr["state"] != "OPEN":
        return [f"it is {pr['state'].lower()}, not open"], [], []
    gaps, waits, notes = [], [], []
    if pr["isDraft"]:
        gaps.append("it is a draft; mark it ready for review")
    if pr["headRefOid"] != head:
        gaps.append(f"the head is {pr['headRefOid']}, not the verified {head}; "
                    "get a verdict on it, or show the patch is the same")
    if pr["mergeable"] == "CONFLICTING":
        gaps.append("it conflicts with its base; resolve the conflict")
    elif pr["mergeable"] != "MERGEABLE":
        waits.append("the host is still working out whether it can merge")
    if pr["reviewDecision"] == "CHANGES_REQUESTED":
        gaps.append("a reviewer requested changes; address them and ask for another review")
    elif pr["reviewDecision"] == "REVIEW_REQUIRED":
        gaps.append("a required review is missing; report it, it is not yours to bypass")

    commit = pr["commits"]["nodes"][0]["commit"]
    contexts = (commit["statusCheckRollup"] or {}).get("contexts") or {"pageInfo": {"hasNextPage": False}, "nodes": []}
    if contexts["pageInfo"]["hasNextPage"]:
        gaps.append("it has over 100 checks, more than this reads; check them by hand")
    any_required = any(c["isRequired"] for c in contexts["nodes"])
    for c in contexts["nodes"]:
        if c["__typename"] == "CheckRun":
            name, done, passed = c["name"], c["status"] == "COMPLETED", c["conclusion"] in PASSED
        else:
            name, done, passed = c["context"], c["state"] not in ("PENDING", "EXPECTED"), c["state"] == "SUCCESS"
        if passed and done:
            continue
        if any_required and not c["isRequired"]:
            notes.append(f"check {name}, not required, {'failed' if done else 'is still running'}")
        elif done:
            gaps.append(f"check {name} failed; fix its cause")
        else:
            waits.append(f"check {name} is still running")
    if not contexts["nodes"]:
        if no_checks:
            notes.append("no checks reported; the project's own checks are yours to run")
        else:
            gaps.append("no check has reported; wait for them, or pass --no-checks if the project has none")

    if pr["reviewThreads"]["pageInfo"]["hasNextPage"]:
        gaps.append("it has over 100 review threads, more than this reads; check them by hand")
    mine = {viewer, (pr["author"] or {}).get("login")} - {None}
    for t in pr["reviewThreads"]["nodes"]:
        last = (t["comments"]["nodes"] or [{}])[-1]
        replied = t["comments"]["totalCount"] > 1 and (last.get("author") or {}).get("login") in mine
        if not t["isResolved"] and not replied:
            gaps.append(f"unanswered review thread on {t['path']}: {last.get('url')}; fix it or reply with the reason")
    bodies = sum(1 for r in pr["reviews"]["nodes"] if r["body"].strip())
    if pr["comments"]["totalCount"] or bodies or pr["reviews"]["totalCount"] > 100:
        notes.append(f"read these yourself: {pr['comments']['totalCount']} comments, {bodies} review bodies")

    base = pr["baseRef"]["target"]["oid"]
    if moved["ahead_by"] and base != base_checked:
        theirs, theirs_cut = touched(moved)
        ours, ours_cut = touched(own)
        redo = f"update the branch, or run its checks on the two combined and pass --base-checked {base}"
        if theirs & ours:
            gaps.append(f"the base has since changed {', '.join(sorted(theirs & ours)[:5])}, which it touches; {redo}")
        elif theirs_cut or ours_cut:
            gaps.append(f"too many files changed to tell whether the base touched the same ones; {redo}")
        elif not allow_behind:
            gaps.append(f"the base has {moved['ahead_by']} commits it lacks, so its checks did not run on them; {redo}")

    status = pr["mergeStateStatus"]
    if status == "UNKNOWN":
        waits.append("the host is still working out whether it can merge")
    elif status == "BEHIND":
        gaps.append("the host requires the branch to be up to date; update it")
    elif status not in ALLOWS_MERGE and not gaps and not waits:
        gaps.append(f"the host does not allow the merge ({status}): a required check has not reported, "
                    "or a branch rule is unmet; report it, it is not yours to bypass")
    return gaps, waits, notes


def main(argv=None, run=gh):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pull_request")
    p.add_argument("--head", required=True, metavar="SHA", help="full revision the verdict covers")
    p.add_argument("--base-checked", metavar="SHA", help="base revision the checks were run against, combined")
    p.add_argument("--allow-behind", action="store_true", help="accept base commits that touch other files")
    p.add_argument("--no-checks", action="store_true", help="the project reports no checks to the host")
    a = p.parse_args(argv)
    for sha in filter(None, (a.head, a.base_checked)):
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            p.error(f"{sha!r} is not a full 40-character revision")
    try:
        pr, viewer, moved, own = fetch(parse_ref(a.pull_request, run), run)
        gaps, waits, notes = judge(pr, viewer, moved, own, a.head, a.base_checked,
                                   a.allow_behind, a.no_checks)
    except (Unreadable, LookupError, TypeError, ValueError) as error:
        print(f"cannot tell: {type(error).__name__}: {error}", file=sys.stderr)
        return CANNOT_TELL
    for kind, lines in (("gap", gaps), ("waiting", waits), ("note", notes)):
        for line in lines:
            print(f"{kind}: {line}")
    print(f"{'not ready' if gaps else 'waiting' if waits else 'ready'}: {pr['url']} at {pr['headRefOid']}")
    return GAP if gaps else WAITING if waits else READY


if __name__ == "__main__":
    sys.exit(main())
