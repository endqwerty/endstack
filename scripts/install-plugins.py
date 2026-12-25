#!/usr/bin/env python3
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
FULL_SHA = re.compile(r"^[0-9a-fA-F]{40}$")
MANAGED_PREFIX = "../vendor/"


def run_git(cwd, *args):
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def load_plugins(root):
    path = os.path.join(root, "plugins.json")
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    plugins = data.get("plugins")
    if not isinstance(plugins, list):
        raise ValueError("plugins.json: expected a 'plugins' list")
    seen = set()
    for p in plugins:
        name = p.get("name", "")
        repo = p.get("repository", "")
        rev = p.get("revision", "")
        skills = p.get("skills")
        if not isinstance(name, str) or not SAFE_NAME.fullmatch(name):
            raise ValueError(f"plugins.json: invalid plugin name {name!r}")
        if name in seen:
            raise ValueError(f"plugins.json: duplicate plugin {name!r}")
        seen.add(name)
        if not isinstance(repo, str) or not repo.strip() or repo.startswith("-"):
            raise ValueError(f"plugins.json: invalid repository for {name!r}")
        if not isinstance(rev, str) or not FULL_SHA.fullmatch(rev):
            raise ValueError(f"plugins.json: invalid revision for {name!r}")
        if not isinstance(skills, list) or not all(isinstance(s, str) and SAFE_NAME.fullmatch(s) for s in skills):
            raise ValueError(f"plugins.json: invalid skills list for {name!r}")
    return plugins


def at_clean_revision(repo_dir, revision):
    if not os.path.isdir(os.path.join(repo_dir, ".git")):
        return False
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if head.returncode != 0 or head.stdout.strip().lower() != revision.lower():
        return False
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repo_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return status.returncode == 0 and not status.stdout.strip()


def sync_checkout(vendor_dir, repository, revision):
    if at_clean_revision(vendor_dir, revision):
        return False
    if os.path.exists(vendor_dir) and not os.path.isdir(os.path.join(vendor_dir, ".git")):
        shutil.rmtree(vendor_dir)
    if not os.path.isdir(vendor_dir):
        os.makedirs(vendor_dir, exist_ok=True)
        run_git(vendor_dir, "init", "-q")
    remotes = run_git(vendor_dir, "remote").stdout.splitlines()
    if "origin" in remotes:
        run_git(vendor_dir, "remote", "set-url", "origin", repository)
    else:
        run_git(vendor_dir, "remote", "add", "origin", repository)
    shallow = subprocess.run(
        ["git", "fetch", "--depth", "1", "origin", revision],
        cwd=vendor_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if shallow.returncode != 0:
        run_git(vendor_dir, "fetch", "origin")
    run_git(vendor_dir, "checkout", "--detach", "--force", revision)
    actual = run_git(vendor_dir, "rev-parse", "HEAD").stdout.strip()
    if actual.lower() != revision.lower():
        raise RuntimeError(f"{vendor_dir}: checked out {actual}, expected {revision}")
    return True


def is_managed_link(path):
    return os.path.islink(path) and os.readlink(path).startswith(MANAGED_PREFIX)


def sync_links(link_dir, desired):
    os.makedirs(link_dir, exist_ok=True)
    for entry in sorted(os.listdir(link_dir)):
        dst = os.path.join(link_dir, entry)
        if entry not in desired and is_managed_link(dst):
            os.unlink(dst)
    for name, target in sorted(desired.items()):
        dst = os.path.join(link_dir, name)
        if os.path.lexists(dst):
            if is_managed_link(dst):
                if os.readlink(dst) == target:
                    continue
                os.unlink(dst)
            else:
                raise RuntimeError(f"refusing to overwrite unmanaged path: {dst}")
        os.symlink(target, dst)


def prune_vendor(vendor_root, active_names):
    if not os.path.isdir(vendor_root):
        return
    for entry in sorted(os.listdir(vendor_root)):
        if entry in active_names:
            continue
        path = os.path.join(vendor_root, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def install(root=ROOT):
    plugins = load_plugins(root)
    agents_dir = os.path.join(root, ".agents")
    vendor_root = os.path.join(agents_dir, "vendor")
    skills_dir = os.path.join(agents_dir, "skills")
    subagents_dir = os.path.join(agents_dir, "agents")
    os.makedirs(vendor_root, exist_ok=True)

    active_names = {p["name"] for p in plugins}
    prune_vendor(vendor_root, active_names)

    desired_skills = {}
    desired_agents = {}

    for plugin in plugins:
        name = plugin["name"]
        checkout = os.path.join(vendor_root, name)
        sync_checkout(checkout, plugin["repository"], plugin["revision"])

        for skill in plugin["skills"]:
            src = os.path.join(checkout, "skills", skill)
            if not os.path.isfile(os.path.join(src, "SKILL.md")):
                raise RuntimeError(f"plugin {name}: missing skills/{skill}/SKILL.md at {plugin['revision']}")
            if skill in desired_skills:
                raise RuntimeError(f"duplicate plugin skill {skill!r}")
            desired_skills[skill] = f"../vendor/{name}/skills/{skill}"

        plugin_agents = os.path.join(checkout, "agents")
        if os.path.isdir(plugin_agents):
            for entry in sorted(os.listdir(plugin_agents)):
                if not entry.endswith(".md"):
                    continue
                src = os.path.join(plugin_agents, entry)
                if not os.path.isfile(src):
                    continue
                if entry in desired_agents:
                    raise RuntimeError(f"duplicate plugin agent {entry!r}")
                desired_agents[entry] = f"../vendor/{name}/agents/{entry}"

    sync_links(skills_dir, desired_skills)
    sync_links(subagents_dir, desired_agents)
    return {"plugins": len(plugins), "skills": len(desired_skills), "agents": len(desired_agents)}


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    root = args[0] if args else ROOT
    counts = install(root)
    print(f"installed {counts['plugins']} plugin(s), {counts['skills']} skill(s), {counts['agents']} agent(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
