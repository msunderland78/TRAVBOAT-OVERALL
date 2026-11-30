#!/usr/bin/env python3
"""Check scaffold metadata and Git exclusions, without reading environment files."""

import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent.parent


def git(*args, input_text=None):
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], input=input_text,
        text=True, capture_output=True, check=True,
    ).stdout


def main():
    errors = []
    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != ROOT:
        raise ValueError("Initialize Git in the overall repository root first")

    registry = json.loads((ROOT / "config/projects.json").read_text())
    if registry.get("registry_version") != 1:
        errors.append("Unsupported registry version")
    projects = registry.get("projects")
    if not isinstance(projects, list) or not projects:
        raise ValueError("Registry must contain a nonempty projects list")

    seen = {key: set() for key in ("id", "path", "proposed_portal_route")}
    for project in projects:
        for key in (*seen, "name", "status"):
            value = project.get(key)
            if not isinstance(value, str) or not value:
                errors.append(f"Missing or invalid project field: {key}")
                continue
            if key in seen:
                if value in seen[key]:
                    errors.append(f"Duplicate project field: {key}")
                seen[key].add(value)
        if not re.fullmatch(r"[a-z][a-z0-9-]*", project.get("id", "")):
            errors.append("Project IDs must use lowercase letters, digits, and hyphens")
        path = PurePosixPath(project.get("path", ""))
        if (len(path.parts) != 2 or path.parts[0] != "PROJECTS"
                or path.parts[1] in (".", "..") or "\\" in str(path)):
            errors.append("Project paths must be direct children of PROJECTS/")
        route = project.get("proposed_portal_route", "")
        if not re.fullmatch(r"/[a-z][a-z0-9-]*/", route):
            errors.append("Proposed portal routes must have the form /application/")
        url = project.get("repository_url")
        if "repository_url" not in project:
            errors.append("Each project must declare repository_url (null until known)")
        elif url is not None and (not isinstance(url, str)
                                  or not url.startswith("https://")
                                  or "@" in url or "?" in url or "#" in url):
            errors.append("Repository URLs must be credential-free HTTPS URLs or null")

    # Check both future paths and already tracked files. --no-index is essential:
    # ordinary check-ignore skips tracked files, including accidental secrets.
    private = [
        "GLOBAL.env", "GLOBAL.env.backup", ".env", ".env.production",
        "service/private.env", "PROJECTS/new-project/README.md",
        "local/installation.yaml", "secrets/token", "certs/private.key",
        "data/capture.pcap", "logs/service.log", "backups/restore.tar", "tmp/work",
    ]
    private.extend(project["path"] + "/README.md" for project in projects)
    result = subprocess.run(
        ["git", "-C", str(ROOT), "check-ignore", "--no-index", "--stdin"],
        input="\n".join(private) + "\n", text=True, capture_output=True,
    )
    if result.returncode not in (0, 1):
        raise ValueError("Unable to evaluate Git ignore rules")
    ignored = set(result.stdout.splitlines())
    errors.extend(f"Private path is not ignored: {p}" for p in private if p not in ignored)

    tracked_ignored = git("ls-files", "--cached", "--ignored", "--exclude-standard", "-z")
    errors.extend(f"Ignored path is already tracked: {p}"
                  for p in tracked_ignored.split("\0") if p)

    candidates = git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    visible = {p for p in candidates.split("\0") if p}
    required = {"README.md", "AGENTS.md", "GLOBAL.env.example", "config/projects.json",
                "templates/project/.gitignore"}
    errors.extend(f"Required source is missing or ignored: {p}" for p in required - visible)
    json_count = 0
    for relative in sorted(visible):
        if relative.endswith(".json"):
            try:
                json.loads((ROOT / relative).read_text())
                json_count += 1
            except (OSError, ValueError):
                errors.append(f"Invalid or missing JSON: {relative}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(projects)} project entries, {json_count} JSON files, and Git exclusions.")
    print("No deployment, hardware test, or comprehensive secret scan was performed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, AttributeError,
            subprocess.CalledProcessError) as exc:
        # Do not print file contents or subprocess output, which may contain secrets.
        print(f"Check could not complete: {type(exc).__name__}", file=sys.stderr)
        sys.exit(1)
