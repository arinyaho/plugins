"""Print saved, top-level Codex session paths for the requested workspace, newest first."""

import argparse
import json
import os
import subprocess
from pathlib import Path


def scoped_sessions(workspaces, sessions):
    matches = []
    for path in sessions.glob("*/*/*/rollout-*.jsonl"):
        try:
            with path.open("rb") as stream:
                header = json.loads(stream.readline())
            if not isinstance(header, dict) or header.get("type") != "session_meta":
                continue
            meta = header["payload"]
            if not isinstance(meta, dict):
                continue
            cwd = Path(meta["cwd"])
            source = meta.get("source")
            if not cwd.is_absolute() or (isinstance(source, dict) and "subagent" in source):
                continue
            cwd = cwd.resolve()
            workspace = next((parent for parent in (cwd, *cwd.parents) if parent in workspaces), None)
            if workspace is not None:
                matches.append((path.stat().st_mtime_ns, path, workspace))
        except (OSError, ValueError, TypeError, KeyError):
            continue
    return sorted(matches, reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--latest-worktrees", action="store_true", help="print the last saved session time per linked checkout")
    args = parser.parse_args()
    workspace = args.workspace.resolve(strict=True)
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    workspaces = {workspace}
    if args.latest_worktrees:
        listing = subprocess.check_output(["git", "-C", workspace, "worktree", "list", "--porcelain", "-z"])
        workspaces = {Path(os.fsdecode(field[9:])).resolve() for field in listing.split(b"\0") if field.startswith(b"worktree ")}
    reported = set()
    for modified, path, owner in scoped_sessions(workspaces, home / "sessions"):
        if not args.latest_worktrees:
            print(path)
        elif owner not in reported:
            print(f"{modified // 1_000_000_000}\t{owner}")
            reported.add(owner)
