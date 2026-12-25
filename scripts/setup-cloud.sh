#!/bin/sh
set -eu

root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd -P)
skills=${CODEX_HOME:-$HOME/.codex}/skills
test -f "$root/skills/build/SKILL.md"
mkdir -p "$skills"
for file in "$root"/skills/*/SKILL.md; do
    dir=${file%/*}
    link=$skills/${dir##*/}
    [ "$link" -ef "$dir" ] || ln -sT "$dir" "$link"
done

if [ -e AGENTS.md ] || [ -L AGENTS.md ]; then
    echo "Keeping existing $PWD/AGENTS.md. Check that it references $root/ROUTING.md."
else
    printf '%s\n' "For Endstack skill selection consult $root/ROUTING.md. Read matching local skills from $root/skills/<name>/SKILL.md even if absent from the catalog. Respect each project’s own instructions." > AGENTS.md
fi
