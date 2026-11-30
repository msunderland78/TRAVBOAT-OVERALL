#!/usr/bin/env python3
"""Create missing workspace directories without touching application contents."""

import json
from pathlib import Path, PurePosixPath


def main():
    root = Path(__file__).resolve().parent.parent
    registry = json.loads((root / "config/projects.json").read_text())
    if registry.get("registry_version") != 1:
        raise ValueError("Unsupported project registry version")

    paths = ["local", "secrets", "certs", "data", "logs", "backups", "tmp"]
    for project in registry["projects"]:
        path = PurePosixPath(project["path"])
        if (len(path.parts) != 2 or path.parts[0] != "PROJECTS"
                or path.parts[1] in (".", "..") or "\\" in str(path)):
            raise ValueError("Project paths must be direct children of PROJECTS/")
        paths.append(str(path))

    # Validate all destinations before making any directories.
    for relative in paths:
        path = root / relative
        resolved = path.resolve()
        if root not in resolved.parents:
            raise ValueError("Workspace directory resolves outside the repository")
        if path.exists() and not path.is_dir():
            raise ValueError("Workspace directory is occupied by a file")

    created = 0
    for relative in paths:
        path = root / relative
        if not path.exists():
            path.mkdir(parents=True)
            created += 1
    print(f"Workspace ready: {created} directories created; existing contents preserved.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f"Bootstrap failed: {exc}")
