# pstack in Codex

TL;DR: Use the installed skill files and the tools advertised in the current session. Apply these translations to every pstack playbook and worker brief. The user's scope, repository instructions and approval settings govern all actions, including commits, pushes, PRs and merges.

For a request for wording, candidates, or a design, return that artifact. Applying a suggested change to the application requires implementation scope. During a rewrite, inventory existing public callers and exports before editing. Preserve their final contracts unless the user requested a migration, and exercise the original call after the change. When the requested end state already exists, verify it directly.

## Installation and entry points

Run these commands in a shell. Start a new Codex chat and select the pstack poteto-mode skill from the skill picker, or mention `$pstack:poteto-mode` explicitly.

```sh
codex plugin marketplace add arinyaho/plugins --ref codex/pstack-support
codex plugin add pstack@arinyaho-pstack
```

Resolve references from the installed SKILL.md. Its plugin root is two directories above the skill directory. For another pstack skill, read `skills/<name>/SKILL.md` under that root. Open local playbooks, scripts, guide pages and worker prompts relative to their owning file. Use the installed paths in every worker brief. For the three cursor-team-kit dependencies, read the bundled instructions in `references/cursor-team-kit/control-cli.md`, `control-ui.md` or `deslop.md` under the plugin root. Use the task's actual base ref when reviewing a diff. Report any required check that remains outstanding.

## Tools and workers

- Use the shell and rg for Cursor's Bash, Read, Grep and Glob operations. Use the available patch tool for edits.
- For AskQuestion, use an available user-input tool or ask in chat. For the todolist, use the plan tool when available or track the playbook steps in chat.
- Map Task to the available spawn_agent tool. For a standalone delegate, pass fork_turns="none" when supported and include its complete brief. Inherit the session model by default. Wait for completion with the advertised wait tool and inspect the result. For poteto-agent or comment-sicko, include the installed path to the corresponding agents/<name>.md role and its worker instructions. Treat its model and background frontmatter as Cursor metadata.
- For readonly workers, use enforced isolation when required and available. A request to avoid writing is only an instruction. For a read-only investigation, starting the parent CLI with `-s read-only` gives inherited workers the same restriction. If the required isolation is unavailable, report the blocked step.
- For resume, use followup_task or the available message/resume tool with the existing worker ID. Pass attachment paths explicitly, wait for worker completion and inspect its evidence. For a cloud_base_branch, use a worktree based on the requested ref when local execution meets the task. Workers share the checkout unless the session supplies isolation. Give concurrent writers disjoint paths. Use the actual session concurrency limit.
- When delegation is unavailable, perform steps that one agent can verify. Identify any independent review or multi-model comparison that is still outstanding.

## Models and setup

Default each role to the session model and effort. Cursor provider slugs and fallback chains apply only in Cursor. Use an override only when chosen by the user and supported by the actual tool schema. Distinct roles on one model are a same-model panel.

For setup-pstack, show the available choices, collect the requested roles and budget, and confirm before persisting. Use `pstack-models.md` under `$CODEX_HOME` (default `~/.codex`) for pstack's role preferences. Read it before model selection when it exists. Use role names from setup-pstack, with inherit-parent as the default. This file is read by pstack skills. Omit Cursor's .mdc frontmatter, provider migrations and Cursor-model discovery.

## Cross-vendor review

For arena cross-judging and for the decision-trail review in show-me-your-work and figure-it-out, use an authenticated Claude Code CLI when the operator has authorized a Claude review. Assemble a concise, standalone review brief containing the rubric, candidates or decisions, relevant evidence and remaining uncertainties. Include only material authorized for the external provider. Pipe the brief on stdin from a neutral directory:

```sh
claude -p --tools '' --strict-mcp-config --no-session-persistence --output-format json < review-brief.txt > review-result.json
jq -e '.is_error == false and (.result | type == "string" and length > 0) and (.modelUsage | keys | any(startswith("claude-")))' review-result.json
jq -r '.modelUsage | keys[]' review-result.json
jq -r .result review-result.json
```

Use the returned model ID and substantive verdict. The coordinator checks each disputed factual claim locally and records its disposition. If authentication, network access or output verification fails, report the missing review. A same-model worker can supply extra findings. For a sandboxed session, use the host's authorized external review step if the local CLI cannot reach its provider. Explicitly mention any outstanding human feedback.

## Hosted delivery

For automate-me, correct, maintain-verification-skill and poteto-mode, carry the authorized local result through a feature branch, a PR against the operator's target, and its hosted checks. In a sandbox with a protected Git index or unavailable GitHub identity, let the coordinator perform the authorized staging, commit, push and PR operations using the actual verified patch. Preserve a failing-test commit before the fix when the bug playbook calls for it. Confirm the PR head matches the tested SHA and verify the actual regression command ran in hosted CI. Keep the user's merge boundary. Human feedback for a personal mode must come from its intended user.

## PR monitoring

Run the installed `skills/poteto-mode/scripts/watch-pr/watch-pr` through a shell with Bun and an authenticated GitHub CLI. On first use the script installs the locked dependencies next to the installed script, so that directory must be writable. Pass the owner, repository and PR explicitly when the current checkout is different. Use the polling command for a watch and `--status-only` for a snapshot. Interpret its terminal reason before claiming merge readiness.

## Project skills and chat history

Create and maintain repository skills under `.agents/skills/<name>/SKILL.md`. Map Cursor's built-in `create-skill` to the installed Codex `skill-creator`. For a generated explicit-only skill, include `policy.allow_implicit_invocation: false` in `agents/openai.yaml`; Cursor frontmatter alone does not enforce this policy in Codex. Keep edits to user-authored skills outside the plugin cache. Verify discovery through the Codex skill catalog in that repository. A workspace-write sandbox can protect .agents and .git. For an authorized repository skill authoring run, start with the existing .agents/skills directory as an explicit writable root (Codex CLI --add-dir). This grants skill-file access independently of Git staging. If a required write is denied, preserve the complete proposed skill in a writable staging directory or a patch. Report the protected destination and distinguish staging from successful registration.

For recall, reflect, automate-me and the decision log, use a workspace-scoped chat tool if available. In Codex CLI, run `python3 <plugin-root>/docs/harness/codex-history.py <absolute-workspace>` for the authorized workspace. This prints only matching top-level rollout paths after checking their session metadata. Read relevant messages from those paths. Identify the active thread by its ID, exclude it when the task asks for previous conversations, and apply the requested time window. An ephemeral or unpersisted session can have no file. The current conversation is sufficient for a same-chat summary. Empty results leave earlier history unverified. In a Codex session the worktree audit uses the latest saved session timestamp for each linked checkout. A session started elsewhere can still reference that checkout. Confirm active and pinned chats before cleanup.

## Optional runtimes

For the statechart skill, the installed launcher accepts Node or Bun. TLC also needs a Java runtime, the pinned tla2tools.jar and permission to bind its local Java RMI socket. When mise is unavailable, pass `JAVA` as the absolute Java binary and `TLA2TOOLS` as the absolute jar path. Render ketchup-video with a local video encoder in a writable directory and verify the resulting stream.

## Host features

- Resolve project and user skills through Codex's active skill catalog. Use project AGENTS.md for explicitly requested repository instructions. Read session history through a scoped chat tool when available and authorized.
- Use the current task to continue an authorized loop or watch a run. Cursor custom-mode shortcuts, Bugbot triggers, cloud dashboards and Benny webhook deployments require their respective host services. Report unavailable capabilities and withhold any verdict that depends on them.
- Use the repository's authorized forge CLI or connector for PR actions. A playbook naming an external action does not grant approval to publish, schedule or merge.
