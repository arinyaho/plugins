import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CodexHistoryTest(unittest.TestCase):
    def test_only_top_level_sessions_in_the_requested_tree_are_listed(self):
        root = Path(__file__).resolve().parents[2]
        reader = root / "harness/pstack/codex/docs/harness/codex-history.py"
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            workspace = base / "repo"
            workspace.mkdir()
            sessions = base / "sessions/2026/01/01"
            sessions.mkdir(parents=True)
            for name, cwd, source in [
                ("root", workspace, "cli"),
                ("child", workspace / "app", "exec"),
                ("sibling", base / "repo-other", "cli"),
                ("worker", workspace, {"subagent": {"thread_spawn": {}}}),
            ]:
                meta = {"type": "session_meta", "payload": {"cwd": str(cwd), "source": source}}
                (sessions / f"rollout-{name}.jsonl").write_text(json.dumps(meta) + "\n")
            (sessions / "rollout-incomplete.jsonl").write_text("{")
            output = subprocess.check_output(
                [sys.executable, str(reader), str(workspace)], env={**os.environ, "CODEX_HOME": folder}, text=True
            )
            self.assertCountEqual([Path(line).name for line in output.splitlines()], ["rollout-root.jsonl", "rollout-child.jsonl"])
