import importlib.util
import json
import subprocess
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path
from unittest.mock import patch

server_script = Path(__file__).resolve().parents[2] / "harness/pstack/codex/skills/make-bot-ui/scripts/serve.py"
spec = importlib.util.spec_from_file_location("pstack_buttons", server_script)
buttons = importlib.util.module_from_spec(spec)
spec.loader.exec_module(buttons)


class ButtonTest(unittest.TestCase):
    def test_only_a_same_origin_configured_action_starts_codex(self):
        with buttons.HTTPServer(("127.0.0.1", 0), buttons.Buttons) as server:
            server.actions = {"Check": "Read the public result."}
            server.authority = f"127.0.0.1:{server.server_port}"
            server.workspace = Path.cwd()
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            try:
                result = subprocess.CompletedProcess([], 0, stdout="verified")
                with patch.object(buttons.subprocess, "run", return_value=result) as run:
                    for origin, action, status in [("http://other.invalid", "Check", 403), ("http://" + server.authority, "unregistered", 400), ("http://" + server.authority, "Check", 200)]:
                        conn = HTTPConnection(server.authority, timeout=5)
                        try:
                            conn.request("POST", "/run", json.dumps(action), {"Content-Type": "application/json", "Origin": origin})
                            response = conn.getresponse()
                            self.assertEqual(response.status, status)
                            body = response.read()
                            if status == 200:
                                self.assertEqual(body, b"verified")
                            else:
                                run.assert_not_called()
                        finally:
                            conn.close()
                    run.assert_called_once()
                    self.assertEqual(run.call_args.kwargs["input"], server.actions["Check"])
                    self.assertIn("read-only", run.call_args.args[0])
            finally:
                server.shutdown()
                worker.join()
