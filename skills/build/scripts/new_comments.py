#!/usr/bin/env python3
"""List the comments a change adds. Read-only.

    new_comments.py <base> [--keep <path>:<line>]...

<base> is the branch the change merges into. Compares the working tree, uncommitted and
untracked files included, with the commit the change starts from. A comment that was reworded
in place or moved from another file is not new. License headers and formatter, linter and
build directives pass. Type-check suppressions are listed. `--keep` accepts one listed comment and prints it as kept, for the
pull request to justify.

Reads C-like languages, Python and shell. It does not see Python docstrings.
Exit 0 nothing new or all kept, 1 new comments, 2 cannot tell.
"""
import argparse
import collections
import difflib
import io
import os
import re
import subprocess
import sys
import tokenize

SCRIPT = {".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs", ".qml", ".dart"}
C_LIKE = {".swift", ".kt", ".kts", ".java", ".go", ".rs", ".c", ".h", ".cc", ".cpp", ".hpp", ".cs"}
HASH = {".py", ".sh", ".bash", ".zsh"}
LICENSE = re.compile(r"copyright\b|SPDX-License-Identifier|@license\b", re.I)
GENERATED = re.compile(r"@generated\b|\bcode generated\b.*\bdo not edit\b", re.I)
DIRECTIVE = re.compile(
    r"\s*(?:prettier-ignore|eslint(?:-|\s)|biome-ignore|@ts-check\b|<reference\s|swift-tools-version|swift-format-ignore"
    r"|swiftlint:|clang-format\s|go:[a-z]|@__PURE__|@jsx|@(?:type|typedef|satisfies|import)\b|noqa\b|fmt:|isort:|ruff:"
    r"|pylint:|shellcheck\s|-\*-)")
STRINGS = r'"""[\s\S]*?"""|"(?:\\[\s\S]|[^"\\\n])*"?'
BLOCK = r"(?P<comment>(?<!:)//[^\n]*|/\*[\s\S]*?(?:\*/|\Z))"
REGEX = r"(?:(?<=[(,=:\[!&|?{};>+\n])|(?<=return))[ \t]*/(?![/*>])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\[\n])+/"
TOKENS = {
    "script": re.compile(rf"{STRINGS}|'(?:\\[\s\S]|[^'\\\n])*'?|{REGEX}|{BLOCK}|[`{{}}]"),
    "c": re.compile(rf"{STRINGS}|'(?:\\[^\n]{{1,9}}?|[^'\\\n])'|`[^`]*`|{BLOCK}"),
    "shell": re.compile(r"\\[\s\S]|\"(?:\\[\s\S]|[^\"\\])*\"?|\$'(?:\\[\s\S]|[^'\\])*'?|'[^']*'?|(?P<comment>(?:(?<=\s)|(?<![\s\S]))#[^\n]*)"),
}
TEMPLATE_TEXT = re.compile(r"(?:\\[\s\S]|\$(?!\{)|[^`$\\])*(?:`|\$\{|\Z)")
HEREDOC = re.compile(r"((?<!<)<<-?[ \t]*\\?([\"']?)([A-Za-z_]\w*)\2[^\n]*\n)([\s\S]*?)(?=^[ \t]*\3[ \t]*$)", re.M)
Comment = collections.namedtuple("Comment", "line text")


class CannotTell(Exception):
    pass


def git(*args):
    done = subprocess.run(["git", *args], capture_output=True)
    if done.returncode:
        raise CannotTell(done.stderr.decode(errors="replace").strip() or f"git {args[0]} failed")
    return done.stdout.decode(errors="replace")


def script_comments(text):
    """Comments outside template text; code inside `${ }` counts, however deep it nests."""
    found, open_braces, at = [], [], 0
    while token := TOKENS["script"].search(text, at):
        at = token.end()
        if token["comment"]:
            found.append((token.start(), token["comment"]))
        elif token[0] == "{":
            open_braces.append("{")
        elif token[0] == "`" or token[0] == "}" and open_braces and open_braces.pop() == "${":
            template = TEMPLATE_TEXT.match(text, at)
            at = template.end()
            if template[0].endswith("${"):
                open_braces.append("${")
    return found


def raw_comments(path, text):
    """(offset, comment) for every comment in `text`, in order."""
    extension = os.path.splitext(path)[1]
    if extension == ".py":
        starts = [0]
        for line in text.splitlines(keepends=True):
            starts.append(starts[-1] + len(line))
        try:
            return [(starts[t.start[0] - 1] + t.start[1], t.string)
                    for t in tokenize.generate_tokens(io.StringIO(text).readline) if t.type == tokenize.COMMENT]
        except (tokenize.TokenError, SyntaxError) as error:
            raise CannotTell(f"{path} does not parse: {error}") from error
    if extension in SCRIPT:
        return script_comments(text)
    kind = "c" if extension in C_LIKE else "shell"
    if kind == "shell":
        text = HEREDOC.sub(lambda m: m[1] + re.sub(r"[^\n]", " ", m[4]), text)
    return [(m.start(), m["comment"]) for m in TOKENS[kind].finditer(text) if m["comment"]]


def comments(path, text):
    """The comments in `text` that need a reason, consecutive comment lines joined into one."""
    if GENERATED.search(text[:1000]):
        return []
    groups, last = [], None
    for offset, comment in raw_comments(path, text):
        line = text.count("\n", 0, offset) + 1
        whole = not text[text.rfind("\n", 0, offset) + 1:offset].strip()
        if line == 1 and comment.startswith("#!"):
            continue
        body = re.sub(r"^(?:/{2,}|/\*+|#+)|\*/$", "", comment)
        if last == line - 1 and whole and not comment.startswith("/*"):
            groups[-1][1].append((comment, body))
        else:
            groups.append((line, [(comment, body)]))
        last = line if whole and not comment.startswith("/*") else None
    found = []
    for line, parts in groups:
        if any(LICENSE.search(body) for _, body in parts):
            continue
        kept = [(line + i, comment) for i, (comment, body) in enumerate(parts) if not DIRECTIVE.match(body)]
        if kept:
            found.append(Comment(kept[0][0], "\n".join(" ".join(c.split()) for _, c in kept)))
    return found


def compare(old, new):
    """(comments of `new` that are not in `old`, texts gone from `old`); a reworded one is neither."""
    added, gone = [], []
    matcher = difflib.SequenceMatcher(None, [c.text for c in old], [c.text for c in new], autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        before, after = old[i1:i2], new[j1:j2]
        close = sorted(((difflib.SequenceMatcher(None, b.text, a.text).ratio(), a, b) for a in after for b in before),
                       key=lambda pair: -pair[0])
        for ratio, a, b in close:
            if ratio >= 0.5 and a in after and b in before:
                after.remove(a)
                before.remove(b)
        added += after
        gone += [b.text for b in before]
    return added, gone


def new_comments(base):
    """[(path, Comment)] the working tree adds to the commit it starts from."""
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    start = git("merge-base", git("rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}").strip(), "HEAD").strip()
    changed = git("diff", "--name-only", "--no-renames", "-z", start).split("\0")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z").split("\0")
    known = set(git("ls-tree", "-r", "--name-only", "-z", start).split("\0"))
    added, gone = [], collections.Counter()
    for path in sorted(set(changed + untracked)):
        if os.path.splitext(path)[1] not in SCRIPT | C_LIKE | HASH:
            continue
        old = comments(path, git("show", f"{start}:{path}")) if path in known else []
        new = []
        if os.path.isfile(path) and not os.path.islink(path):
            with open(path, encoding="utf-8", errors="replace") as file:
                new = comments(path, file.read())
        more, less = compare(old, new)
        added += [(path, comment) for comment in more]
        gone.update(less)
    fresh = []
    for path, comment in added:
        if gone[comment.text]:
            gone[comment.text] -= 1
        else:
            fresh.append((path, comment))
    return fresh


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("base")
    parser.add_argument("--keep", action="append", default=[], metavar="PATH:LINE")
    args = parser.parse_args(argv)
    try:
        found = {}
        for path, comment in new_comments(args.base):
            place = f"{path}:{comment.line}"
            found[place] = f"{found[place]}  {comment.text}" if place in found else comment.text
        stray = sorted(set(args.keep) - set(found))
        if stray:
            raise CannotTell(f"--keep {stray[0]}: no new comment starts there")
    except (CannotTell, OSError) as error:
        print(f"cannot tell: {error}", file=sys.stderr)
        return 2
    for place, text in found.items():
        first, *rest = text.split("\n")
        print(f"{'kept ' if place in args.keep else ''}{place}: {first[:160]}" + (f" (+{len(rest)} lines)" if rest else ""))
    new = len(found) - len(set(args.keep))
    print(f"{new} new comment(s)" + ("; delete one that repeats the code or that a simple rename or type replaces. "
                                     "--keep a published API's doc, or a line that simple code cannot say: "
                                     "bad code is worse than a comment" if new else ""))
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
