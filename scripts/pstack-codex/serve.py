"""Serve buttons for operator-defined Codex tasks on loopback."""
import argparse
import html
import json
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Buttons(BaseHTTPRequestHandler):
    def reply(self, status, body, content_type="text/plain; charset=utf-8"):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get("Host") != self.server.authority or self.path != "/":
            return self.reply(404, "Unknown page")
        buttons = "".join(f"<button>{html.escape(label)}</button>" for label in self.server.actions)
        self.reply(200, """<!doctype html><meta charset=utf-8><title>Codex tasks</title>
<h1>Codex tasks</h1>""" + buttons + """<pre aria-live="polite"></pre>
<script>const out=document.querySelector('pre'), buttons=document.querySelectorAll('button');
for(const b of buttons)b.onclick=async()=>{for(const x of buttons)x.disabled=true;
out.textContent='Running…';try{const r=await fetch('/run',{method:'POST',
headers:{'Content-Type':'application/json'},body:JSON.stringify(b.textContent)});
out.textContent=await r.text()}catch(e){out.textContent='Request failed'}
finally{for(const x of buttons)x.disabled=false}};</script>""", "text/html; charset=utf-8")

    def do_POST(self):
        if self.headers.get("Host") != self.server.authority or self.headers.get("Origin") != "http://" + self.server.authority:
            return self.reply(403, "Invalid origin")
        if self.path != "/run" or self.headers.get_content_type() != "application/json":
            return self.reply(400, "Expected a JSON action")
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096:
                return self.reply(400, "Invalid request size")
            action = json.loads(self.rfile.read(size))
            if not isinstance(action, str) or action not in self.server.actions:
                return self.reply(400, "Unknown action")
        except (ValueError, UnicodeError):
            return self.reply(400, "Invalid request")
        try:
            run = subprocess.run(
                ["codex", "exec", "--ignore-user-config", "--ephemeral", "-s", "read-only", "--skip-git-repo-check", "-"],
                input=self.server.actions[action], cwd=self.server.workspace, capture_output=True, text=True, timeout=180,
            )
        except (OSError, subprocess.TimeoutExpired):
            return self.reply(503, "Codex could not complete the task")
        if run.returncode:
            return self.reply(502, f"Codex exited with status {run.returncode}")
        self.reply(200, run.stdout.strip())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", type=Path, help="JSON object mapping button labels to fixed prompts")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--port", type=int, default=0)
    args = parser.parse_args()
    actions = json.loads(args.actions.read_text())
    if not isinstance(actions, dict) or not actions or not all(isinstance(label, str) and label.strip() and isinstance(prompt, str) and prompt.strip() for label, prompt in actions.items()):
        parser.error("actions must map nonempty labels to nonempty prompts")
    with HTTPServer(("127.0.0.1", args.port), Buttons) as server:
        server.actions = actions
        server.workspace = args.workspace.resolve(strict=True)
        server.authority = f"127.0.0.1:{server.server_port}"
        print("http://" + server.authority, flush=True)
        server.serve_forever()
