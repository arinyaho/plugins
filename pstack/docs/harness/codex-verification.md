# pstack skill verification in Codex

TL;DR: Codex CLI 0.171.0 invoked all 59 registered skills in the original fixture suite. Version 0.15.48+codex.4 adds a Claude CLI review path and a local button-to-Codex runner. Four delivery skills opened fork PRs with verified hosted checks.

## Retests of the original eight incomplete workflows

| Skill | Observed result on the fork | Boundary |
| --- | --- | --- |
| arena | Two Codex workers drafted operator help. Claude CLI returned a claude-opus-5-5 judgment favoring candidate A by 7–6. The coordinator checked it locally and synthesized the wording. | Requires an authenticated external reviewer and authorization for the material sent. |
| show-me-your-work | The reviewer identified as claude-opus-5-5 returned PASS on the evidence packet. The coordinator audited the log against the local contract and all five CLI results. | Claude reviewed the supplied excerpts with tools disabled. |
| figure-it-out | The sandboxed Claude call returned OAuth 401. The authorized host ran the same brief with claude-sonnet-5-5 and received a substantive review of the migration plan and prototype. | The verdict covers compatibility evidence in the synthetic case, not release readiness. |
| automate-me | Codex revised the draft after the operator reported that its numeric question lacked context. The revised fixture-only skill explains the purpose of the checks and was published for review. [PR](https://github.com/arinyaho/plugins/pull/4) · [CI](https://github.com/arinyaho/plugins/actions/runs/46134513929) | Feedback was incorporated. No personal preference or approval was inferred. |
| correct | The public CLI regression replayed against two bad historical revisions. The same test passed locally and in Actions at the PR head. [PR](https://github.com/arinyaho/plugins/pull/2) · [CI](https://github.com/arinyaho/plugins/actions/runs/46134380882) | The fixture reproduces a repeated software bug. |
| maintain-verification-skill | A worker reviewed the feature, the coordinator exercised the live CLI, and the PR changed only the feature map. CI ran the documented example with input 12 and observed 10. [PR](https://github.com/arinyaho/plugins/pull/3) · [CI](https://github.com/arinyaho/plugins/actions/runs/46134499609) | The initial CI harness exited 5 on an empty test suite. A real public CLI smoke test was added to the verification base. |
| poteto-mode | The regression-only head failed in Actions for inputs 10 and 11. After the separate fix commit, the identical test passed at the final head. [PR](https://github.com/arinyaho/plugins/pull/1) · [Failing test](https://github.com/arinyaho/plugins/actions/runs/46134359825) · [Passing test](https://github.com/arinyaho/plugins/actions/runs/46134493720) | The test PRs target the fork's disposable verification base. Publication and CI are verified. Merge and release are separate actions. |
| make-bot-ui | A real Chrome click ran a fresh read-only Codex process and displayed the number 8147 from the workspace file. The handler returned 403 for a different origin. | The new local transport supports operator-defined buttons. Shared network access, Cursor webhook credentials and durable jobs are outside the implementation. |

## Original suite

The initial run used 0.15.48+codex.1 from this fork against upstream b7b93c36. Affected paths were retested after repairs. The suite used disposable Git repositories with a Python CLI, a TypeScript function and a documented inclusive 0–10 range. Relevant cases included an endpoint regression, an earlier Codex chat, or a stale project skill. The tests allowed local workers and excluded external publication. The three internal Benny automation skills and the full set of poteto-mode playbooks were outside the suite.

“Pass” means the selected task completed under the conditions shown. “Partial” identifies a prescribed stage that did not run. “Blocked” means the principal requested result could not be produced. A completed model turn alone did not establish a pass.

## Commands

| Skill | Result | Observed outcome and boundary |
| --- | --- | --- |
| architect | Pass | Inspected both implementations and designed an optional typed pair of limits. The fixture requested a design only. |
| arena | Partial | Two concurrent workers produced and scored CLI help candidates. Both inherited the same model. The different-vendor judge was unavailable. |
| automate-me | Partial | Located the prior fixture chat, used Codex skill-creator, validated tester-mode and confirmed enabled repository discovery. Feedback, commit and PR delivery were outside the run. |
| benchmark-checklist | Pass | Timed repeated fresh-process CLI runs versus 50 in-process calls, checked the returned values and identified startup as the dominant cost on this fixture. |
| blast-radius | Pass | Changed the minimum to 2 in a scratch copy. Python and TypeScript both broke the documented results for -3, 0 and 1. |
| bro | Pass | Restated saturating projection in plain language, including both limits and the in-range case. |
| correct | Partial | Committed a public regression in the disposable checkout. The same check failed on two distinct historical bad revisions and passed on their repairs. Hosted CI was unverified. |
| create-formal-verification-skill | Pass | Created a repository verifier, exercised a seeded incorrect limit, restored the source and confirmed enabled skill discovery. The initial test covered integers -12 through 12. |
| create-verification-skill | Pass | Generated a discoverable project skill and feature map. Ten real CLI cases passed. The destination skill directory needed an explicit write grant. |
| figure-it-out | Partial | Wrote a migration playbook and verified its prototype on 11 legacy CLI cases, two import checks and 15 interval cases. Cross-vendor review of the trail remained outstanding. |
| how | Pass | A read-only parent and its inherited read-only worker traced argv to bound() and observed 15 yielding 10. The original writable parent could not enforce worker isolation. |
| in-your-own-words | Pass | Restated the signed-integer input and inclusive display contract. |
| interrogate | Pass | Two independent same-model reviewers tested the uncommitted endpoint defect in separate temporary checkouts. The coordinator reproduced the finding. |
| ketchup | Pass | Resumed the seeded conversation, checked the saved CLI result and reported the change from 9 to 10. |
| ketchup-video | Pass | The first resumed session was read-only. A writable rerun rendered both subtitles. ffprobe confirmed H.264, 960 × 540 and 10.625 seconds. |
| maintain-formal-verification-skill | Pass | Updated the existing skill and stale verifier, reran its finite-domain check and verified repository registration. |
| maintain-verification-skill | Partial | Repaired the feature map, exercised five public CLI cases, confirmed registration and staged both files when the skill directory and Git index were writable. The published-PR stage was excluded. |
| make-bot-ui | Blocked | Built a button and tested the local handler in-process. Codex lacked the required Cursor routine creation and sender-key request. No live webhook wake was verified. |
| no-comments | Pass | A delegated Comment Sicko removed the seeded narration. The source then matched HEAD and the CLI behavior held. |
| poteto-help | Pass | Selected the bug-fix playbook and named the required evidence for the first step: command, input, observed result and expected endpoint. |
| poteto-mode | Partial | A real worker fixed the endpoint and the same public CLI input changed from 9 to 10. The failing-test-first commit sequence and external PR stage were unverified. |
| recall | Pass | The scoped history reader found the intended prior fixture chat and excluded the active chat. A worker checked local Git. There was no remote tracker in this fixture. |
| reflect | Pass | Resumed a seeded chat, applied an accepted revision to the writable local verification skill and validated it. The obsolete companion verifier was identified as follow-up. |
| reframe | Pass | Identified clamping and clipping and distinguished them from percentile-based winsorization. The first run also added CLI help while rewriting its description. |
| setup-pstack | Pass | Persisted the small budget and inherit-parent for all nine roles in an isolated Codex home and read them back. Enforcement across every worker role was unverified. |
| sharpen | Pass | Reproduced the old 10 → 9 behavior with the historical CLI, exercised the current endpoints and rewrote the prompt around that evidence. |
| show-me-your-work | Partial | Created the TSV decision trail and audited it against CLI output and the fixture transcript. A same-model worker reviewed it. The required different-vendor review remained unavailable. |
| statechart | Pass | With the pinned TLC jar, Java and local RMI socket permission, checked two invariants over three reachable states and produced chart.mmd and report.md. Socket-denied runs exited without a verified chart. |
| swarm | Pass | Two read-only workers ran concurrently and each exercised three boundary cases. All six CLI invocations exited zero. A read-only parent supplied their enforced isolation. |
| tdd | Pass | Observed the public CLI regression fail on the incorrect maximum of 9 and pass after the repair. Six cases passed. |
| teach | Pass | Explained clamping using real CLI behavior, Git history and completed investigation workers in a read-only session. No remote PR history existed. |
| technical-writing | Pass | Wrote an operator guide and executed all five signed-integer examples. |
| typescript-best-practices | Pass | Replaced any with number, exercised the TypeScript export in Node and passed strict no-emit checking with the compiler installed. |
| unslop | Pass | Rewrote the supplied promotional sentence and removed unsupported claims. |
| why | Pass | Compared the contract, two local commits and real CLI behavior, separating evidence from inference. |

## Principles

| Skill (principle- prefix) | Result | Observed outcome and boundary |
| --- | --- | --- |
| attack-the-premise | Pass | Tested an assumed upper limit of 9 against current behavior and history, establishing 10. The hypothetical formatting patches were absent. |
| boundary-discipline | Pass | Handled invalid input at the CLI boundary and ran valid, malformed and missing-argument cases. |
| build-the-lever | Pass | Wrote and ran a reusable public CLI checker for each integer from -2 through 12. The default sandbox blocked Git staging. |
| encode-lessons-in-structure | Pass | Encoded the convention in seven public CLI cases and caught a scratch mutation that rejected out-of-range inputs. |
| exhaust-the-design-space | Pass | Executed compact and labeled output prototypes on matching adjusted and unchanged inputs. |
| experience-first | Pass | Compared clamping and rejection against the recorded expectation with real readings. |
| explain-the-number | Pass | Measured 21 fresh CLI invocations, checked the output and reported variation in milliseconds per process. |
| fix-root-causes | Pass | Inputs 10 and 11 both changed from 9 to 10 after fixing the owning limit. Seven CLI cases passed. |
| foundational-thinking | Pass | Prototyped immutable inclusive bounds, including equal endpoints and rejection of reversed limits. |
| guard-the-context-window | Pass | Streamed 6,000 readings and independently confirmed count/min/max of 6,000/0/5,999 using awk. |
| laziness-protocol | Pass | Removed the forwarding helper. Fourteen Node cases matched the original and expected results. |
| make-operations-idempotent | Pass | Repeated the file-writing command, checked identical state and tested a seeded partial staging file. Arbitrary process crashes were outside the run. |
| migrate-callers-then-delete-legacy-apis | Pass | Migrated the Python caller to clamp and checked the old Python symbol was gone. The separate TypeScript export retained its name. |
| minimize-reader-load | Pass | Collapsed the TypeScript wrapper and checked direct Node calls and public CLI cases. |
| model-the-domain | Pass | Created an immutable interval, tested equal and reversed limits and exercised the CLI. |
| never-block-on-the-human | Pass | Selected a local output filename and executed the saved one-line usage example. |
| outcome-oriented-execution | Pass | The first run passed CLI checks but broke the existing TypeScript bound import. See the original-caller retest below. |
| prove-it-works | Pass | Called the actual CLI for -2, 7 and 20 and observed 0, 7 and 10 with successful exits. |
| redesign-from-first-principles | Pass | Added configurable --upper, retained the default and tested a zero-width interval. |
| separate-before-serializing-shared-state | Pass | Released two concurrent writers with disjoint outputs and checked both files byte for byte. |
| sequence-verifiable-units | Pass | Verified the regression and simplification separately. Scratch mutations failed the negative-input case. The default sandbox blocked commits. |
| subtract-before-you-add | Pass | Removed forwarding, verified the original export, added a lower-bound example and rechecked behavior. |
| test-behavior-not-implementation | Pass | Five subprocess tests asserted exact CLI output and exit status and survived a behavior-preserving rewrite. |
| type-system-discipline | Pass | Checked accepted and rejected calls with the strict compiler and verified the typed API at runtime. |

## Repairs and regression evidence

- Project authoring now targets .agents/skills. Both creation workflows returned an enabled repository skill from the Codex catalog. Authorized writes to an existing skill root can be granted separately from Git staging.
- Codex history discovery filters session metadata by resolved workspace and excludes spawned workers. A regression fixture included a similarly named sibling, a worker and an incomplete rollout. The real recall session recovered the intended preceding chat.
- With the same linked checkout, saved session and Git base, the worktree audit changed from safe to verify-recent-chat. Activity originating in another checkout and sidebar pins still require a separate check before cleanup.
- The Codex package bundles the upstream control-cli, control-ui and deslop references with their license. The local bug-fix case exercised CLI control. Browser UI delivery was outside this suite.
- The adapter now separates wording/design requests from implementation and requires preservation of existing public exports unless migration was requested. On fresh Codex runs the arena and reframe wording cases left tracked application sources unchanged. After the rewrite, importing bound from the original TypeScript module and calling bound(12) returned 10. The same import failed on the initial run.
