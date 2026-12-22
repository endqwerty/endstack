#!/usr/bin/env python3
"""Find writing patterns a script can decide in Markdown or plain text. Read-only.

    check_prose.py [--doc] <file>...     `-` reads standard input
    --doc   adds the documentation rules: headings, semicolons, abbreviations, long sentences

Code blocks, inline code, link targets, HTML, block quotes and frontmatter are skipped, and so
is text inside straight double quotes. Each line names the match and its fix. A flagged line
can still be right: a name or a quotation stays as it is.
Exit 0 clean, 1 something found, 2 a file could not be read.
"""
import argparse
import re
import sys

MAX_WORDS, MAX_STEP_WORDS = 25, 20
FILLER = {"in order to": "to", "due to the fact that": "because", "at this point in time": "now",
          "it is important to note that": "", "it's worth noting that": "", "it is worth noting that": ""}
RULES = [
    (r"[—–]|(?<=\w) -{1,2} (?=\w)", "dash", "use a period or a comma"),
    (r"[“”‘’]", "curly quote", "use a straight quote"),
    (r"[\U0001F300-\U0001FAFF\u2600-\u26FF\u2705\u2728\u274C]", "emoji", "delete it"),
    (r"\b(?:additionally|crucial(?:ly)?|delv(?:e|es|ing)|foster(?:s|ing)?|pivotal|showcas(?:e|es|ing)|testament"
     r"|underscor(?:e|es|ing)|vibrant)\b", "AI vocabulary", "use a plain word or cut it"),
    (r"\b(?:serves?|stands?) as\b|\bboasts?\b", "inflated verb", "say 'is' or 'has'"),
    (r"\b(?:utili[sz](?:e|es|ed|ing)|leverag(?:es|ed|ing)|leverage (?=the|a|our|its)\b)", "inflated verb", "say 'use'"),
    (r"\bnot (?:just|only|merely)\b[^.!?]{1,80}?,? but\b", "'not just X, but Y'", "state the point"),
    (r"\b(?:" + "|".join(k.replace(" ", r"\s+") for k in FILLER) + r")\b", "filler", None),
    (r"\b(?:I hope this helps|let me know if|feel free to|happy to help|great question)\b", "chatbot phrase", "delete it"),
    (r"\bexperts (?:believe|say|agree)\b|\bstudies show\b", "vague attribution", "name the source or delete it"),
]
DOC_RULES = [
    (r";", "semicolon", "split the sentence"),
    (r"\b(?:e\.g\.|i\.e\.|(?<!/)etc\b\.?|viz\.)", "Latin abbreviation", "write 'for example' or 'that is', or finish the list"),
    (r"\w\(e?s\)", "'(s)'", "use the plural"),
    (r"(?-i:(?<![\w/.~@-])[a-z]+/[a-z]+(?![\w/-]|\.\w))", "slash", "say 'or' or 'and', and put a path in code font"),
    (r"\bplease\b", "please", "give the instruction"),
]
STEP_RULE = (r"\b(?:simply|easy|easily|quickly|just)\b", "minimizer in a step", "delete it")
STEP = re.compile(r"\s*\d+[.)]\s")
ITEM = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+")


def blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))


def indented_code(match):
    """Blank an indented block, unless it continues a list item."""
    before = [line for line in match.string[:match.start()].split("\n") if line.strip()]
    return match[0] if before and (ITEM.match(before[-1]) or before[-1][0] in " \t") else blank(match)


def prose(text):
    """`text` with everything that is not the writer's prose replaced by spaces, offsets kept."""
    text = re.sub(r"\A---\n.*?\n---(?=\n|\Z)", blank, text, flags=re.S)
    text = re.sub(r"^([ \t>]*)(`{3,}|~{3,})[^\n]*\n.*?(?:^[ \t>]*\2[`~]*[ \t]*$|\Z)", blank, text, flags=re.S | re.M)
    text = re.sub(r"(?:\A|(?<=\n\n))(?:(?: {4}|\t)(?!\s*(?:[-*+]|\d+[.)])\s)[^\n]*(?:\n|\Z))+", indented_code, text)
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"(`+)(?!`)(?:(?!\n\s*\n).)+?(?<!`)\1(?!`)", lambda m: re.sub(r"[^\n]", "x", m[0]), text, flags=re.S)
    text = re.sub(r"(?<=\])\([^)\n]*\)|<[^>\n]+>|https?://\S+|&#?\w+;", blank, text)
    text = re.sub(r"^[ \t]*>[^\n]*", blank, text, flags=re.M)
    return re.sub(r'"[^"\n]{1,200}"', lambda m: "x" * len(m[0]), text)


def sentences(text):
    """(offset, sentence, whether it is in a numbered step), joined across wrapped lines."""
    start, block = 0, []

    def flush():
        if block:
            joined = "\n".join(line for _, line in block)
            marker = ITEM.match(joined)
            at = marker.end() if marker else 0
            for part in re.split(r"(?<=[.!?:])\s+", joined[at:]):
                yield block[0][0] + joined.index(part, at), part, bool(STEP.match(joined))
                at = joined.index(part, at) + len(part)
    for line in text.split("\n"):
        if not line.strip() or line.lstrip().startswith(("#", "|")) or ITEM.match(line):
            yield from flush()
            block = []
        if line.strip() and not line.lstrip().startswith(("#", "|")):
            block.append((start, line))
        start += len(line) + 1
    yield from flush()


def check(text, doc=False):
    """[(line, message)]"""
    clean, found = prose(text), []

    def add(offset, message):
        found.append((clean.count("\n", 0, offset) + 1, message))
    for pattern, name, fix in RULES + (DOC_RULES if doc else []):
        for m in re.finditer(pattern, clean, re.I):
            shown = re.sub(r"\s+", " ", m[0].strip())
            if name == "filler":
                word = FILLER[shown.lower()]
                fix_here = f"say '{word}'" if word else "delete it"
            else:
                fix_here = fix
            add(m.start(), f"{name}: {shown!r}; {fix_here}")
    if doc:
        offset, level, titles = 0, 0, 0
        for line in clean.split("\n"):
            m = re.match(r"(#{1,6})\s+\S", line)
            if m:
                depth = len(m[1])
                titles += depth == 1
                if depth == 1 and titles == 2:
                    add(offset, "second h1; keep one per page")
                if level and depth > level + 1:
                    add(offset, f"heading skips from level {level} to {depth}; use level {level + 1}")
                level = depth
            if STEP.match(line):
                pattern, name, fix = STEP_RULE
                for s in re.finditer(pattern, line, re.I):
                    add(offset + s.start(), f"{name}: {s[0]!r}; {fix}")
            offset += len(line) + 1
        for at, sentence, step in sentences(clean):
            words = len(re.findall(r"[^\s*_\[\]()]*\w[^\s]*", sentence))
            limit = MAX_STEP_WORDS if step else MAX_WORDS
            if words > limit:
                add(at, f"sentence of {words} words: {' '.join(sentence.split()[:6])!r}...; split it (limit {limit})")
    return sorted(found)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--doc", action="store_true", help="add the documentation rules")
    p.add_argument("files", nargs="+")
    a = p.parse_args(argv)
    total = 0
    for name in a.files:
        try:
            if name == "-":
                text = sys.stdin.read()
            else:
                with open(name, encoding="utf-8") as f:
                    text = f.read()
        except (OSError, UnicodeDecodeError) as error:
            print(f"{name}: cannot read: {error}", file=sys.stderr)
            return 2
        for line, message in check(text, a.doc):
            total += 1
            print(f"{name}:{line}: {message}")
    print(f"{total} problem(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
