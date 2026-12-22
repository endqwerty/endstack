#!/usr/bin/env python3
"""Lint skills/: frontmatter, size, portability, links. Exit 1 on any problem."""
import os, re, sys

CORE = {"build", "babysit", "ship", "autopilot-full", "verify"}
CORE_MAX = 2200      # bytes, SKILL.md of a core delivery skill
OTHER_MAX = 6000     # bytes, SKILL.md of any other skill; detail goes in references/
DESCRIPTION_MAX = 200  # characters; a visible description is paid on every request
POLICY = "agents/openai.yaml"  # Codex reads allow_implicit_invocation here; false keeps a skill out of its catalog
POLICY_TEXT = "policy:\n  allow_implicit_invocation: false\n"
# Each problem names its fix, so the agent that trips a check can repair it in the same pass.
FORBIDDEN = [
    (r"`(?:gh|git|npm|bun|npx|pnpm|yarn|curl)\b[^`]*`", "command in backticks",
     "state the outcome instead, such as 'open a pull request'"),
    (r"(?<![\w-])(?:Task|Read|Edit|Bash|Grep|TodoWrite) tool\b", "harness tool name",
     "name the role or action, such as 'a separate worker, if the harness has one'"),
    (r"/(?:loop|schedule)\b", "harness slash command",
     "describe the behaviour, such as 'if the harness can repeat a check, use it'"),
    (r"\b(?:claude|anthropic|codex|openai|gpt|grok|opus|sonnet|haiku|gemini|composer)\b", "model or provider name",
     "ask for 'a different provider or model family, if available'"),
    (r"\b(?:cursor|t3 ?code)\b", "harness name", "say 'the harness'"),
    (r"~/\.[a-z]|\.mdc\b", "harness config path", "say 'the global rules' or 'the project rules'"),
]


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        k, sep, v = line.partition(":")
        if sep and not line.startswith(" "):
            fm[k.strip()] = v.strip().strip("\"'")
    return fm


def check(root, only=None):
    problems = []
    skills = os.path.join(root, "skills")
    for name in sorted(os.listdir(skills)):
        d = os.path.join(skills, name)
        main = os.path.join(d, "SKILL.md")
        if not os.path.isdir(d) or (only and name not in only):
            continue
        if not os.path.isfile(main):
            problems.append(f"{name}: no SKILL.md; add one or delete the directory")
            continue
        text = open(main, encoding="utf-8").read()
        fm = frontmatter(text)
        if fm is None:
            problems.append(f"{name}: missing frontmatter; start SKILL.md with a block of name: and description: lines between two --- lines")
        else:
            if fm.get("name") != name:
                problems.append(f"{name}: frontmatter name {fm.get('name')!r} != directory; make them the same")
            if not fm.get("description"):
                problems.append(f"{name}: empty description; say what the skill does and when to use it")
            elif len(fm["description"]) > DESCRIPTION_MAX:
                problems.append(f"{name}: description over {DESCRIPTION_MAX} characters; cut it to the trigger, the body holds the rest")
            for line in re.match(r"---\n(.*?)\n---\n", text, re.S).group(1).splitlines():
                k, _, v = line.partition(": ")
                v = v.strip()
                # YAML rejects ": " in a plain scalar and cuts it at " #"; installers that parse strictly skip the skill.
                if v and v[0] not in "\"'" and (": " in v or " #" in v or v.endswith(":")):
                    problems.append(f"{name}: unquoted {k} value holds ': ' or ' #', which strict YAML rejects; quote the value")
            explicit = fm.get("disable-model-invocation") == "true"
            policy = os.path.join(d, POLICY)
            # Exact bytes, not YAML reading: endstack writes these files, so nothing else should pass.
            hidden = os.path.isfile(policy) and open(policy, "rb").read() == POLICY_TEXT.encode()
            if explicit and not hidden:
                problems.append(f"{name}: explicit-only skill needs {POLICY} with allow_implicit_invocation: false; copy it byte for byte from another hidden skill")
            elif os.path.isfile(policy) and not explicit:
                problems.append(f"{name}: has {POLICY} but not disable-model-invocation; add the flag or delete the file")
        limit = CORE_MAX if name in CORE else OTHER_MAX
        if len(text.encode()) > limit:
            problems.append(f"{name}: SKILL.md {len(text.encode())} bytes > {limit}; move detail into references/ and link it, or cut")
        for dirpath, _, files in os.walk(d):
            for f in files:
                if not f.endswith(".md"):
                    continue
                p = os.path.join(dirpath, f)
                body = open(p, encoding="utf-8").read()
                rel = os.path.relpath(p, root)
                for pat, why, fix in FORBIDDEN:
                    for m in re.finditer(pat, body, re.I):
                        line = body.count("\n", 0, m.start()) + 1
                        problems.append(f"{rel}:{line}: {why}: {m.group(0)[:40]!r}; {fix}")
                for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", body):
                    t = m.group(1)
                    if re.match(r"(https?:|mailto:)", t):
                        continue
                    if not os.path.exists(os.path.normpath(os.path.join(dirpath, t))):
                        problems.append(f"{rel}: broken link {t}; fix the path or drop the link")
        problems += check_files(root, name)
    return problems


def check_files(root, name):
    """Every bundled file is reached from the skill's own Markdown, and every script has a test."""
    problems, d = [], os.path.join(root, "skills", name)
    pages, files = {}, []
    for dirpath, dirs, names in os.walk(d):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for f in names:
            rel = os.path.relpath(os.path.join(dirpath, f), d)
            files.append(rel)
            if f.endswith(".md"):
                with open(os.path.join(dirpath, f), encoding="utf-8") as page:
                    pages[rel] = page.read()
    for rel in sorted(files):
        base = os.path.basename(rel)
        if rel in ("SKILL.md", POLICY) or (rel.startswith("scripts" + os.sep) and base.startswith("test_")):
            continue
        if not any(base in text for page, text in pages.items() if page != rel):
            problems.append(f"{name}: {rel} is never mentioned in the skill, so no agent opens it; link it where it applies or delete it")
        if rel.startswith("scripts" + os.sep):
            test = os.path.join("scripts", f"test_{os.path.splitext(base)[0]}.py")
            if test not in files:
                problems.append(f"{name}: {rel} has no test; add {test}")
    return problems


def check_readme(root):
    """README.md's skill table and counts match skills/."""
    path = os.path.join(root, "README.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    real = sorted(n for n in os.listdir(os.path.join(root, "skills")) if os.path.isdir(os.path.join(root, "skills", n)))
    table = re.search(r"\| Group \| Skills \|\n\|[^\n]*\n((?:\|[^\n]*\n)+)", text)
    if not table:
        return ["README.md: no '| Group | Skills |' table; restore it"]
    listed = re.findall(r"[a-z][a-z0-9-]*", re.sub(r"\([^)]*\)", "", " ".join(row.split("|")[2] for row in table[1].splitlines())))
    problems = [f"README.md: skill table lacks {n}; add it to a row" for n in real if n not in listed]
    problems += [f"README.md: skill table lists {n}, which is not in skills/; drop it" for n in listed if n not in real]
    problems += [f"README.md: skill table lists {n} twice; keep one" for n in sorted(set(listed)) if listed.count(n) > 1]
    for pattern, count in ((r"(\d+) role skills", len(real) - len(CORE & set(real))), (r"\((\d+) skills\)", len(real))):
        found = re.findall(pattern, text)
        if not found:
            problems.append(f"README.md: no count matching {pattern!r}; restore it")
        problems += [f"README.md: says {n} where skills/ has {count}; correct the number" for n in found if int(n) != count]
    return problems


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--only=")]
    only = next((a[7:].split(",") for a in sys.argv[1:] if a.startswith("--only=")), None)
    root = args[0] if args else os.path.join(os.path.dirname(__file__), "..")
    probs = check(root, only) + ([] if only else check_readme(root))
    for p in probs:
        print(p)
    print(f"{len(probs)} problem(s)")
    sys.exit(1 if probs else 0)
