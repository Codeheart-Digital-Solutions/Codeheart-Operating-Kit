Last updated: 2026-12-23T23:10:21Z (UTC)

# Coordinate Cross-Tool Task

Use this runbook only when a user or assignment selects another tool's agent, currently a Claude
CLI advisor, implementer or independent reviewer commissioned from a Codex coordinator. Ordinary
planning, implementation and delegation continue with the current tool and need nothing here.

Audience: hybrid

Intent:
Let an accountable coordinator commission a Claude CLI session through an independent relay,
remain available to the user, and receive the original question or reply after yielding. Guide
optional first-use setup without making Claude, an account or a relay a Kit prerequisite.

Success:
The selected agent receives a complete brief through the installed helper, its original reply or
blocker reaches the exact coordinator chat or is retained at a known attempt path, and the
coordinator assesses it and continues the same session when needed.

Agent judgment boundary:
The coordinator chooses ordinary brief wording, attempt identifiers and timing within existing
authority. It must not invent preferences, models, permissions, recipients or chat authority,
substitute a provider silently, copy credentials, or let the relay make substantive choices.

Stop boundary:
Stop and return to the user or responsible owner when the selected tool is not installed or not
signed in, a relay or return route is missing, stale or unauthorized, a permission is denied, a
required gate fails, or the requested change exceeds the assignment's authority.

## Routing

| Field | Value |
| --- | --- |
| Intent family | Cross-tool commissioning, continuation and result return. |
| Owner | Managed Operating Kit procedure; consumer operational reference for local choices. |
| Scope | One named assignment with its own attempts; never a standing orchestration service. |
| Authority source | The owning plan or assignment record and the user's actual instructions. |
| Execution surface | `codeheart-operating-kit coordination` helper plus the host's native chat tools. |
| Preconditions | Explicit cross-tool choice, ready CLI and sign-in on this machine, authorized relay and return route. |
| Evidence | Ignored attempt directory, plus durable conclusions in the owning plan or log. |

Read `../reference/cross-tool-coordination-contract.md` for request, attempt-record and brief
shapes, and `../reference/agent-task-coordination.md` for assignment and acceptance rules.

## Tested Support

The executable recipe was qualified with a Codex desktop coordinator, an independent ordinary
Codex relay chat with temporary transport workers, and CLI-owned Claude sessions on one macOS
host. The helper's consultation, continuation and denial paths were exercised with the app-bundled
Claude Code CLI 2.1.286; an older 2.1.153 CLI rejects `--permission-prompts`, which the helper
reports as `unsupported_invocation`. The helper builds for Windows, but Windows process tests,
live Claude and desktop wakeup, cross-host delivery and Claude-led reverse execution are not
qualified. The helper runs the executable directly; a Windows `.cmd` or `.bat` wrapper would be
interpreted by `cmd.exe` with its own quoting rules and is not supported. Host messaging behavior
can change; recheck it when a send is rejected or does not wake the coordinator. The relay's
forwarder runs only in the Codex desktop JavaScript tool-execution runtime with its native send
and shell tools; an unfamiliar native result is reported as `uncertain`, never as delivered.

## User-Facing Flow

Do not offer cross-tool delegation at every plan. Explain it when the user asks or when it is
materially useful, for example:

```text
We can continue with Codex. If you want Claude to implement or review, I can guide that setup;
it requires your own working access to Claude.
```

If the user declines, continue natively and do not offer again in this conversation or assignment.
Persist a decline only at a scope the user agrees to. Do not turn one person's choice into a team
default.

When the user selects Claude, reuse an existing clear choice and sufficient setup authority.
Otherwise ask one decision at a time:

1. Confirm the role and any model preference the user or local reference already set.
2. If the CLI is missing, explain what it is and use the tooling-readiness route below to offer
   installation; do not install merely because it is absent.
3. Explain that Claude use requires the user's own account or approved organization access and
   may be chargeable under that account. Link the current official guidance; create no account,
   purchase or usage commitment.
4. If sign-in is missing, ask the user to complete Claude's own sign-in flow in a terminal they
   can see. Passwords, tokens and MFA codes stay in that flow, never in chat or files.
5. If access still is not available, offer the choices: configure it now, use the current tool for
   this assignment, or pause.
6. Ask where to remember the agreed non-secret arrangement: only this assignment, the user's
   personal preferences, this repository, or the coordination home.
7. If no usable relay exists, show the exact proposed relay chat, return recipient and messages,
   and ask for that chat and message authority before creating anything.

End with the result in plain words: what was set up, where it is remembered, and that the
assignment can now be commissioned.

## Operator Notes

- Check CLI presence through `handle-tooling-readiness.md`. Check sign-in with the CLI's supported
  status command (for example `claude auth status`) and recheck after the user signs in. A missing
  login is expected first-use state, not a helper failure, and is handled before writing a request.
- Shared preferences do not prove readiness on another person's machine; authentication is per
  machine in the tool's own credential storage.
- Remember choices at the agreed scope: assignment record; personal ignored user layer
  (`.codeheart/user/`); repository reference `docs/repo/reference/agent-coordination.md`; or the
  coordination home's reference. Ordinary native operation needs no reference file.
- Shared references record policy and role choices: which CLI distribution, model, permission
  profile name and `permission_prompts` value each role uses, and who approved them. Exact host
  values, such as the absolute executable path, its observed version and profile file paths, stay
  in the ignored local layer (for example `.codeheart/user/agent-coordination.local.yaml`) or in
  the assignment's private record. Never commit machine paths to a shared reference.
- Create the repository reference from the installed starter
  `../templates/agent-coordination-reference.md` only when it is absent. When it exists, change
  only the specifically agreed entries. Kit repair, sync and upgrade never overwrite it.
- A member repository links to its coordination home's reference with a repository URL plus
  relative path, or an established local link. Verify home identity against the existing
  portfolio configuration when relying on membership. Never derive a path from a home ID, guess a
  chat by title, or enroll a repository silently.
- A relay locator is configuration, not authority to message or create chats. Missing, stale or
  mismatched routes produce a clear question to the reference owner.
- Keep machine paths, session artifacts and private evidence in ignored local state.

## Execution Path

### 1. Prepare

1. Read the consumer reference for relay, host, model, permission profile and evidence-root
   choices, then resolve them into concrete values from the assignment record or the ignored
   local settings. Reuse values that are already approved there; ask the owner or user only for a
   genuinely missing decision or access. Never let the relay choose them.
2. Use the executable path that those approved settings name. Do not substitute whatever `claude`
   a `PATH` lookup finds unless the approved setting says to. Confirm the file exists and run it
   with `--version`; record the observed version with the attempt. If the version differs from
   the one recorded for the approved setting, note the change; an unsupported flag will surface
   as `unsupported_invocation`, never as a silent fallback.
3. Select the Operating Kit helper the relay will run, using the exact path named in the ignored
   local settings or a verified installation. Confirm it yourself before dispatch: `--version`
   reports a release that includes `coordination`, and `coordination --help` lists
   `invoke-claude` and `record-delivery`. The repository's installed guidance version does not
   prove that the relay's `PATH` resolves the same helper; an older one rejects the subcommand
   before Claude starts. If no suitable helper is available, follow `handle-tooling-readiness.md`.
   Do not silently install or update, change `PATH`, or leave the transport worker to look for
   alternatives. Confirm also that the installed Kit contains
   `.codeheart/kit/docs/agent-interface/scripts/forward-prepared-message.js`; the relay loads
   that exact file. Without it, keep the attempt's earlier commissioned route or upgrade first.
4. Write the brief from the owning records. Apply the
   [governing epic handoff](../reference/agent-task-coordination.md#governing-epic-at-handoff)
   when preparing or updating an epic assignment. For an approved implementation plan, use the
   native goal by default: open the brief with the supported `/goal <condition>` invocation for the
   current phase, aimed at a real handoff such as source review. Honor an explicit opt-out.
5. Write the request JSON with every concrete value, a new `attempt_id`, the exact return chat,
   and `session.mode` `new`, or `resume` with the retained session for the same assignment.
   Set `working_directory` to the repository this attempt changes; when work moves to another
   repository, resume the same session in a new attempt from that repository. With an explicit
   `dontAsk` profile, confirm a new profile once with harmless probes first; see the contract's
   permission profiles section.
6. Note the attempt directory `<state_root>/attempts/<assignment_id>/<attempt_id>/` in the
   assignment record before dispatch.

### 2. Dispatch And Yield

Send the relay one compact envelope and then yield to the user. Fill the forwarder loader from
the contract's "Deterministic Forwarding" section with the script path and every input except
the outcome:

```text
Transport request for assignment <assignment_id>, attempt <attempt_id>.
Relay: create a dedicated temporary worker for this assignment, pass the worker instructions
below unchanged, and return control. Never reuse a worker from another assignment, busy or idle.
Same-assignment continuation may reuse its worker only after the preceding attempt has ended.
If capacity is unavailable, report this assignment as unstarted with the actual error; do not
silently queue it or interrupt another invocation. Name assignment and attempt in every status;
dispatch acceptance is not launch or completion evidence.
Worker instructions:
Run: "<verified helper path>" coordination invoke-claude --request "<request path>"
Wait on that same process through ordinary tool output yields; do not restart it.
When it has ended, run the forwarder loader below once in one JavaScript tool-execution cell.
Paste the helper's complete stdout JSON object unchanged as INPUT.outcome and change nothing
else. The forwarder reads the message itself, sends exactly one notice and records the result;
do not read, retype or send message arguments yourself and do not run record-delivery.
<filled forwarder loader>
If the cell prints next_owner "relay", or the loader or helper fails before printing a result,
report that output or error unchanged in your own reply and stop. Do not resend, retry, edit
records, delete a claim, or use another tool, helper or recipient. A status that reaches only
your native parent is not a successful report-back.
Authorized recipient: <coordinator chat> on <host>. Do not read, summarize or act on the reply.
```

The helper names a `message_file` only when this invocation wrote it, which covers every outcome
after the attempt directory exists: replies, CLI failures, `session_locked`, `launch_failed` and
`helper_interrupted`. A `fallback_message` covers failures before an attempt record exists, a
message file that could not be written, and `attempt_exists`. For `attempt_exists` the notice is
a new refusal, not the earlier result: the earlier attempt, message and delivery record stay
unchanged and nothing is resent. The forwarder handles both. It sends a fallback once without
recording it and returns a blocker for helper output that is not one JSON outcome, such as a
helper that failed to start. Nothing is queued or retried.

If the relay's runtime cannot run the loader (no JavaScript tool execution, native send tool or
shell tool), the relay reports that host-support blocker instead of forwarding by hand. Attempts
commissioned before the forwarder was adopted keep the dispatch instructions they were given.

Keep each worker bound to its assignment and current attempt in the existing chat or assignment
record. With several active assignments, dispatch a separate temporary worker for each; do not
wait for the first helper to finish before dispatching the next. Workers send directly to the
requesting ordinary chat. Do not route results through a native parent or subagent recipient.
Apply the contract's [Dispatch Identity And Status](../reference/cross-tool-coordination-contract.md#dispatch-identity-and-status)
evidence before saying work started, completed or was delivered; an old worker result cannot
describe a new attempt. This binding concerns transport workers, not the substantive session's
approved reuse. No scheduler or queue is introduced.

While work runs, the coordinator may discuss other matters. It does not poll transcripts or
duplicate the delegated investigation. It actively waits only when its next decision depends on
the result.

### 3. Receive And Assess

1. Read the original reply (inline, or the referenced `stdout.jsonl` result field) and
   `attempt.json`. Check status, actual session, exit and permission denials.
2. `response_captured` means a reply exists. It is not acceptance. You are the primary reviewer:
   examine the delivered work and evidence against the intended outcome and scope, and verify
   consequential claims. Use the [additional review rule](../reference/agent-task-coordination.md#verification-and-additional-review)
   and assess any findings yourself without repeating the investigation.
3. For a consequential review, report to the user the original locator, core findings and their
   significance, your own assessment including disagreement, recommended disposition and residual
   uncertainty. During discovery, planning or discussion, report before amending and follow
   `../../planning-workflows/runbooks/review-planning-document.md`.
4. Answer within your mandate or refer the question to the [authorized owner](../reference/agent-task-coordination.md#delegated-decisions-and-escalation).
   Once answered, resume the same session with a new attempt. During authorized implementation,
   routine corrections stay within the existing grant. Return material changes to the owner.
5. For active implementation, continue from assessment to the next authorized action: send
   consolidated corrections, accept and commission the next phase, or report a concrete blocker.
   A progress summary does not discharge that responsibility. Apply "Continue Through Handoffs"
   in `../reference/agent-task-coordination.md`, including discussion and pause handling. If an
   additional native reviewer is pending, follow "Waiting For Delegated Work" in
   `../reference/codex-task-operations.md` before yielding.
6. Record accepted conclusions, the substantive session locator and acceptance in the owning plan
   or log. Do not author a separate report per message.

### 4. Recover

- No notice arrived but the result is needed: read the known attempt directory once.
  `delivery.json` shows `pending`, `sent`, `rejected` or `uncertain`. Pending without
  `delivery-claim/` means nothing was sent by the forwarder; pending with a claim means a send
  may have started before an interruption. Check your chat history, then read the original reply
  from the attempt. Do not resend, relaunch, or remove the claim; see the contract's forwarder
  outcomes for `refused`, `recording_failed` and `uncertain`.
- `session_locked`: another attempt holds the session. Find it from the recorded lock owner.
- `helper_interrupted` or a record left `preparing`, `launching` or `running`: effects are
  uncertain. Inspect the child process, the original output, the worktree and external state
  before anything else. When both recorded processes have ended, run `coordination release-lock`
  for that exact attempt. If the CLI process was never recorded, verify manually that no CLI
  process for the session remains and pass that statement with `--manual-verification`.
- `release-lock` stays refused while a recorded process ID is alive, which includes a reused ID,
  or when the lock is empty or unreadable. No statement overrides those refusals, and there is no
  automatic recovery. The owner either establishes actual ownership and exit (for example, the
  process ID now belongs to an unrelated program and the original CLI has ended), records that
  verification in the assignment record and only then removes that one lock file, or hands the
  work to an explicitly new
  session that keeps the uncertain attempt as evidence. Before resuming overlapping work,
  reconcile the old attempt's effects and make sure no competing writer remains.
- `unsupported_invocation`: the installed CLI rejected the fixed flags. Report the original
  stderr; do not retry with other flags. Check official CLI documentation and update the recipe.
- Never delete a lock silently, replay an uncertain action, or let two writers drive one session.
  A local lock cannot detect a writer on another host or outside the helper.

## Stop Conditions

- The selected provider is unavailable and the user has not chosen native work or a pause.
- A required value, relay, recipient or chat authority is missing, stale or ambiguous.
- A permission denial or failed gate blocks the next dependent step. Return it unchanged; do not
  rephrase, escalate or route it through another agent.
- The work would exceed the assignment, change permissions, or need a decision outside the
  coordinator's mandate.

## Evidence And Validation

- Attempt directories, raw output and message files stay ignored and private. Do not print them
  in full, commit them or send them to other recipients.
- Durable records keep only accepted findings, decisions and the session and attempt locators.
- After acceptance, once no correction, review or recovery needs them, generated duplicates and
  logs may be removed through ordinary authorized cleanup. Keep unfinished attempts and locks.
- Validate a new arrangement with one harmless consultation that returns a reply to the
  coordinator after it yields, before relying on it for implementation.
- For dispatch changes, use a bounded two-assignment probe: keep A running, dispatch B, and
  verify distinct workers and launches before A completes. Check an old completion cannot stand
  in for B, unavailable capacity is reported as unstarted, and neither invocation is repeated.
  Reuse the helper's local concurrency and forwarder binding tests for their mechanical boundaries;
  those tests do not prove that the relay chose the correct native dispatch operation.
