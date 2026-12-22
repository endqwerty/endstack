import copy, importlib.util, io, json, os, unittest
from contextlib import redirect_stderr, redirect_stdout

spec = importlib.util.spec_from_file_location("ready_pr", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ready_pr.py"))
rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
HEAD, BASE, OTHER = "a" * 40, "b" * 40, "c" * 40


def check(name="ci", status="COMPLETED", conclusion="SUCCESS", required=False):
    return {"__typename": "CheckRun", "name": name, "status": status, "conclusion": conclusion, "isRequired": required}


def thread(author, resolved=False, count=2):
    return {"isResolved": resolved, "path": "x.py", "comments": {"totalCount": count, "nodes": [{"author": author and {"login": author}, "url": "U"}]}}


def pull(checks=(check(),), threads=(), more_threads=False, more_checks=False, **over):
    pr = {"url": "https://github.com/o/r/pull/7", "state": "OPEN", "isDraft": False, "headRefOid": HEAD,
          "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", "reviewDecision": None, "author": {"login": "me"}, "comments": {"totalCount": 0},
          "reviews": {"totalCount": 0, "nodes": []}, "baseRef": {"target": {"oid": BASE}},
          "reviewThreads": {"pageInfo": {"hasNextPage": more_threads}, "nodes": list(threads)},
          "commits": {"nodes": [{"commit": {"statusCheckRollup": {"contexts": {
              "pageInfo": {"hasNextPage": more_checks}, "nodes": list(checks)}} if checks else None}}]}}
    pr.update(over)
    return pr


def run(pr, *args, moved=(), own=("x.py",), viewer="viewer", head=HEAD):
    def gh(*a):
        if a[:2] == ("repo", "view"):
            return json.dumps({"url": "https://github.com/o/r"})
        if "graphql" in a:
            return json.dumps({"data": {"viewer": {"login": viewer}, "repository": {"pullRequest": copy.deepcopy(pr)}}})
        files = moved if a[-1].endswith(f"{pr['headRefOid']}...{BASE}") else own
        return json.dumps({"ahead_by": len(moved), "files": [f if isinstance(f, dict) else {"filename": f} for f in files]})
    out = io.StringIO()
    with redirect_stdout(out), redirect_stderr(out):
        code = rp.main(["7", "--head", head, *args], gh)
    return code, out.getvalue()


class ReadyTest(unittest.TestCase):
    def assertRun(self, code, text, *args, **kw):
        got, out = run(*args, **kw)
        self.assertEqual(got, code, out)
        self.assertIn(text, out)

    def test_ready(self):
        self.assertRun(0, f"ready: https://github.com/o/r/pull/7 at {HEAD}", pull([check(), check("s", conclusion="SKIPPED")]))
        self.assertRun(1, "no check has reported", pull(()))
        self.assertRun(0, "no checks reported", pull(()), "--no-checks")

    def test_the_host_blocking_the_merge_is_never_ready(self):
        for status, code in (("BLOCKED", 1), ("BEHIND", 1), ("DIRTY", 1), ("NEW_STATE", 1), ("UNKNOWN", 4), ("UNSTABLE", 0), ("HAS_HOOKS", 0)):
            with self.subTest(status):
                self.assertRun(code, "ready" if not code else "the host", pull(mergeStateStatus=status))
        waiting = pull([check(status="IN_PROGRESS", conclusion=None)], mergeStateStatus="BLOCKED")
        self.assertRun(4, "still running", waiting)

    def test_state_gaps(self):
        for over, text in [({"state": "MERGED"}, "merged, not open"), ({"state": "CLOSED"}, "closed, not open"),
                           ({"isDraft": True}, "draft"), ({"headRefOid": OTHER}, f"not the verified {HEAD}"),
                           ({"mergeable": "CONFLICTING"}, "conflicts"),
                           ({"reviewDecision": "CHANGES_REQUESTED"}, "requested changes"),
                           ({"reviewDecision": "REVIEW_REQUIRED"}, "required review")]:
            with self.subTest(over):
                self.assertRun(1, text, pull([check()], **over))

    def test_checks(self):
        self.assertRun(1, "check ci failed", pull([check(conclusion="CANCELLED")]))
        self.assertRun(4, "check ci is still running", pull([check(status="IN_PROGRESS", conclusion=None)]))
        self.assertRun(4, "whether it can merge", pull([check()], mergeable="UNKNOWN"))
        self.assertRun(1, "check b failed", pull([check(status="QUEUED", conclusion=None), check("b", conclusion="FAILURE")]))
        self.assertRun(0, "check opt, not required, failed",
                       pull([check(required=True), check("opt", conclusion="FAILURE")]))
        status = {"__typename": "StatusContext", "context": "legacy", "state": "ERROR", "isRequired": True}
        self.assertRun(1, "check legacy failed", pull([status]))
        self.assertRun(4, "check legacy is still", pull([dict(status, state="EXPECTED")]))
        self.assertRun(1, "over 100 checks", pull([check()], more_checks=True))

    def test_threads(self):
        self.assertRun(1, "unanswered review thread on x.py: U", pull(threads=[thread("bot")]))
        self.assertRun(1, "unanswered", pull(threads=[thread(None)], author=None))
        for t in (thread("bot", True), thread("me"), thread("viewer")):
            self.assertRun(0, "ready", pull(threads=[t]))
        self.assertRun(1, "unanswered", pull(threads=[thread("me", count=1)]))
        self.assertRun(1, "over 100 review threads", pull(more_threads=True))
        self.assertRun(0, "2 comments, 1 review bodies", pull(
            comments={"totalCount": 2}, reviews={"totalCount": 2, "nodes": [{"body": "why?"}, {"body": " "}]}))

    def test_base_moved(self):
        self.assertRun(0, "ready", pull())
        self.assertRun(1, "1 commits it lacks", pull(), moved=["y.py"])
        self.assertRun(0, "ready", pull(), "--allow-behind", moved=["y.py"])
        self.assertRun(1, "changed x.py", pull(), "--allow-behind", moved=["x.py"])
        self.assertRun(1, "changed x.py", pull(), moved=["x.py", "y.py"])
        self.assertRun(1, "changed x.py", pull(), moved=[{"filename": "z.py", "previous_filename": "x.py"}])
        self.assertRun(0, "ready", pull(), "--base-checked", BASE, moved=["x.py"])
        self.assertRun(1, "changed x.py", pull(), "--base-checked", OTHER, moved=["x.py"])
        self.assertRun(1, "too many files", pull(), "--allow-behind", moved=[f"f{i}" for i in range(300)])

    def test_cannot_tell(self):
        self.assertRun(2, "cannot tell", pull(commits={"nodes": []}))
        with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
            rp.main(["7", "--head", "abc123"], None)

    def test_refs(self):
        self.assertEqual(rp.parse_ref("https://ghe.co/o/r/pull/3/files"), ("ghe.co", "o", "r", 3))
        self.assertEqual(rp.parse_ref("o/r#3"), ("github.com", "o", "r", 3))
        with self.assertRaises(rp.Unreadable):
            rp.parse_ref("main")


if __name__ == "__main__":
    unittest.main()
