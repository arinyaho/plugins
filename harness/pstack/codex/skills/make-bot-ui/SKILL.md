---
name: make-bot-ui
description: Build local buttons that launch real Codex tasks and display their results. Use for a bot UI or a local action dashboard.
disable-model-invocation: true
---

In Codex, read [the Codex adapter](../../docs/harness/codex.md) before following this skill.

# Make a local Codex bot UI

Choose the requested tasks with the operator. Write an actions.json object mapping each button label to its fixed prompt. Put input documents in the specified workspace. Start the bundled server with `python3 scripts/serve.py /absolute/path/to/actions.json --workspace /absolute/project`, resolving the script from this skill directory. Report the printed loopback URL. Each click runs a fresh read-only Codex CLI task and displays its last reply. The runner requires local Codex authentication. Keep this local service on loopback.

Drive the real page in a browser, click a button and compare its displayed result with a known workspace fact. Report a failed request or unavailable authentication as a failure. Stop a test server after verification. A production request for a shared tailnet endpoint, an arbitrary webhook sender or durable asynchronous jobs requires a separate transport and authentication design.
