# pstack in Codex

TL;DR: Use the installed skill files and the tools advertised in the current session. Apply these translations to every pstack playbook and worker brief. The user's scope, repository instructions and approval settings govern all actions, including commits, pushes, PRs and merges.

## Installation and entry points

Run these commands in a shell. Start a new Codex chat and select the pstack poteto-mode skill from the skill picker, or mention `$poteto-mode` explicitly.

```sh
codex plugin marketplace add arinyaho/plugins --ref codex/pstack-support
codex plugin add pstack@arinyaho-pstack
```

Resolve references from the installed SKILL.md. Its plugin root is two directories above the skill directory. For another pstack skill, read `skills/<name>/SKILL.md` under that root. Open local playbooks, scripts, guide pages and worker prompts relative to their owning file. Use the installed paths in every worker brief. Invoke external skills such as deslop only when available. Report any required check that remains outstanding.

## Tools and workers

- Use the shell and rg for Cursor's Bash, Read, Grep and Glob operations. Use the available patch tool for edits.
- For AskQuestion, use an available user-input tool or ask in chat. For the todolist, use the plan tool when available or track the playbook steps in chat.
- For Task and generalPurpose, delegate with the session's subagent tools when available and authorized. For poteto-agent or comment-sicko, include the installed path to the corresponding agents/<name>.md role and its worker instructions. Treat its model and background frontmatter as Cursor metadata.
- For readonly workers, use enforced isolation when required and available. A request to avoid writing is only an instruction. If the required isolation is unavailable, report the blocked step.
- For resume, follow up with the existing worker. Pass attachment paths explicitly, wait for worker completion and inspect its evidence. For a cloud_base_branch, use a worktree based on the requested ref when local execution meets the task. A worktree does not supply a remote cloud machine.
- When delegation is unavailable, perform steps that one agent can verify. Identify any independent review or multi-model comparison that is still outstanding.

## Models and setup

Default each role to the session model and effort. Cursor provider slugs and fallback chains apply only in Cursor. Use an override only when chosen by the user and supported by the actual tool schema. Distinct roles on one model are a same-model panel.

For setup-pstack, show the available choices, collect the requested roles and budget, and confirm before persisting. Use `pstack-models.md` under `$CODEX_HOME` (default `~/.codex`) for pstack's role preferences. Read it before model selection when it exists. Use role names from setup-pstack, with inherit-parent as the default. This file is read by pstack skills. Omit Cursor's .mdc frontmatter, provider migrations and Cursor-model discovery.

## Host features

- Resolve project and user skills through Codex's active skill catalog. Use project AGENTS.md for explicitly requested repository instructions. Read session history through a scoped chat tool when available and authorized.
- Use the current task to continue an authorized loop or watch a run. Cursor custom-mode shortcuts, Bugbot triggers, cloud dashboards and Benny webhook deployments require their respective host services. Report unavailable capabilities and withhold any verdict that depends on them.
- Use the repository's authorized forge CLI or connector for PR actions. A playbook naming an external action does not grant approval to publish, schedule or merge.
