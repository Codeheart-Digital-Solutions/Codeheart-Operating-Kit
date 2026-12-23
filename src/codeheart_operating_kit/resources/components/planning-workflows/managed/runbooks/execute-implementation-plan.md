Last updated: 2026-12-23T23:10:21Z (UTC)

# Execute Implementation Plan

Use this runbook when executing an active `*_implementation_doc.md`. Approved implementation
plans run under the implementing tool's native goal mode by default, in Codex and Claude Code.

Use each epic's outcome and acceptance criteria to guide the work. An epic can state its
approach and proof without a task checklist.

Audience: agent-facing

Intent:
Execute an active implementation plan linearly, complete each epic's intended capability, record
meaningful divergence and evidence, and stop before unapproved scope or authority changes.

Success:
The implemented plan satisfies its stated outcomes, validation and review gates pass, execution
evidence is recorded, and lifecycle/catalog visibility is updated where required.

Agent judgment boundary:
The agent may add low-risk tasks required for the epic outcome and choose safe local defaults. It
must not expand scope, skip validation, mark incomplete epics complete, or bypass approval,
release, safety, or routing-standard gates.

Stop boundary:
Stop before executing draft, completed, superseded, or archived plans; before high-impact
unplanned decisions; and before closing an epic whose evidence does not prove the intended
capability.

## Trigger

Use this runbook when the user asks to:

- execute an implementation plan;
- implement a plan, by default under a native goal;
- continue or resume an active `*_implementation_doc.md`;
- run the epics from an implementation document.

If the user asks only to review, explain, or refine a plan, do not execute it.

## Required Read Order

1. Read the root `AGENTS.md`.
2. Read the repository or product docs router that owns the plan path.
3. Read the planning lifecycle reference.
4. Read the referenced implementation plan.
5. Read the nearest product, component, package, or repo README for the plan scope.
6. Read matching runbooks for operational, release, migration, publishing, or controlled work.

Do not read every document by default. Follow the plan's essential context first and expand only
when the changed surface requires it.

## Plan Shape Check

Before execution, confirm the plan is in a valid planning shape:

- standalone plan file;
- plan bundle;
- subplan;
- plan family;
- program folder.

If the plan shape would require broad path churn before execution, stop and ask before moving
files.

## Lifecycle State

Before execution:

- confirm the plan header has `Status: active`;
- confirm mixed/canonical mode metadata validates and identifies this implementation record;
- if the plan is `draft`, `completed`, `superseded`, or `archived`, stop and ask before executing.

During execution:

- keep the plan `Status: active`;
- update the epic's status in the plan at meaningful checkpoints, such as starting work,
  awaiting review, encountering a blocker or completing acceptance. For an existing plan, use
  the epic map or the epic itself without reformatting the plan;
- tick existing checkboxes only after their work is completed and validated;
- update `Last updated` when the plan changes;
- add or preserve revision notes for meaningful scope, decision, strategy, or execution-plan
  changes.

After successful execution:

- set `Status: completed`;
- add `Completed: YYYY-MM-DD`;
- add or preserve `Execution log: <relative/path>`;
- do not archive the plan unless the user explicitly asks or the plan includes an approved archive
  task.

## Whole-Plan Authority And Assignment

Read the whole delivery grant and the existing execution log before selecting effects. The
assignment should name the owning branch, ordered epics, acceptance owner, coherent commits,
normal pushes, PR creation/updates and final boundary. Follow
`../../agent-interface/reference/agent-task-coordination.md` for the complete assignment and
explicit direct report-back. Distinguish draft review, activation-only bookkeeping and whole-plan
execution. A whole-plan request covers the specified implementation, validation and Git checkpoints;
it is not a new user permission decision at each epic.

Before editing, apply "Assignment Workspaces" in that reference: select or reuse the checkout,
coordinate its writer, and record the closure owner and applicable removal authority. Keep a
workspace through its coherent assignment instead of creating one per epic.

Merge, release, adoption and provider effects require included or delegated authority, their named
owner, exact action-time inputs and passing gates. Reuse valid authority while target, scope and
limits still apply. A specific mandatory fresh confirmation or binding tool gate remains binding.
Never invent approval evidence. At starts and transitions, name the phase, Plan/epic outcome and
next actor; use readable names before IDs.

## Native Goal Commissioning

Commission execution of an approved implementation plan with the implementing tool's native goal
by default, unless the user explicitly opts out. Routine changes, discovery, consultation and
review do not get a goal by default. In the same commissioning decision, state the objective,
finish line or phase handoff, constraints, review points and report-back, and carry the user's
actual authority, including an accepted standing goal preference. Do not ask again per epic.

Verify activation from the tool's observable goal status or evaluator evidence, not from text
containing `/goal`. Aim a goal at a real dependency, such as the source-review handoff, so it
returns control with original evidence instead of crossing a review gate or spinning on a
blocker. Keep the plan active when a phase goal ends; continue the next phase with the tool's
supported continuation after delegated acceptance. If native goals are unavailable or cannot be
verified, disclose that and continue only under authorized ordinary execution. Goals add no
permissions, scheduler or notification channel. Tool-specific mechanics live in
`../../agent-interface/reference/codex-task-operations.md` and
`../../agent-interface/reference/claude-code-task-operations.md`; another tool's agent is
commissioned through `../../agent-interface/runbooks/coordinate-cross-tool-task.md`.

## Activation Publication Preflight

When the current user request activates the plan, publish the bounded planning checkpoint before
source implementation:

1. resolve the exact repository, canonical plan, and unambiguous work branch;
2. include only the plan, execution log, and directly required planning metadata;
3. validate the planning checkpoint;
4. create or use the work branch, create an intentional plan-only commit, and normally push it;
5. record repository, branch, paths, commit, normal-push result, and exclusions without secrets.

The activation request itself is approval for this one plan-only branch/use/commit/normal-push
checkpoint; do not ask for a duplicate push prompt. Execution may continue on that active pushed
branch without waiting for a PR or merge.

Activation alone is not authority for unrelated dirty files, unauthorized implementation code, another plan,
PR creation, merge, release, force-push, branch deletion, history rewrite, destructive Git, or a
broader external action. Stop on ambiguity, overlapping dirty paths, auth failure, policy rejection,
or rejected normal push. Preserve and report the local checkpoint; do not bypass the rejection.

A whole-plan assignment may separately cover the later implementation and Git effects. Apply that
existing grant rather than asking again under this activation-only rule.

For a user-requested material update to an active plan, apply the same bounded checkpoint after the
plan/log change validates. Routine checkbox progress does not trigger a publication checkpoint.

## Execution Contract

- Execute epics sequentially.
- Apply the [governing epic handoff](../../agent-interface/reference/agent-task-coordination.md#governing-epic-at-handoff)
  before choosing an approach. Use the full epic and applicable inherited decisions to establish
  its permitted work, constraints, trade-offs and evidence for completion.
- Use any existing checkbox tasks as execution aids.
- Choose local design, files, functions, tests and debugging within the plan. Add necessary
  low-risk work to deliver the epic outcome. You may substitute a simpler method within those
  choices. Return material changes under [Corrections and Replanning](#corrections-and-replanning).
- Before building a method that changes who can operate or materially adds to what the operator
  must do in normal use or recovery, check its basis in the epic, governing handoff or binding
  requirement. If the added obligation has no existing basis, return the choice to the director
  with what the whole procedure will require, which failure it addresses, and whether a simpler
  supported method would suffice. Wait for that decision before building the affected method.
  Proceed with ordinary implementation choices and tests within the agreed limits.

  Include waiting, coordination, retries and cleanup in the operating cost when judging whether
  the method is [proportionate](../README.md#proportionate-approach). If the method compromises a
  required architectural or product boundary, or a binding control makes the agreed operation
  infeasible, return the conflict before proceeding with the affected work. The director resolves
  it within delegated authority and amends the affected epic when its scope changes. An in-scope
  clarification stays in the existing assignment.
- Return a material outcome, scope, dependency, cost or authority change to the delegated director
  for plan amendment. Apply [delegated decisions and escalation](../../agent-interface/reference/agent-task-coordination.md#delegated-decisions-and-escalation)
  before seeking higher approval. Involve the user when the decision or confirmation belongs to them.
- Keep necessary low-risk corrections inside the named epic. A separate routine repair uses
  `handle-routine-change.md` with a visible relationship, never as an escape from epic acceptance.
- Preserve unrelated user work.
- Mark an epic complete only after validation and required review pass.

### Corrections And Replanning

Continue ordinary debugging within the epic’s agreed approach and limits. Pause the affected
work and its dependents when a consequential assumption fails or when a proposed control or
cumulative fixes would materially change the approach, impose a new operating or maintenance
obligation, or cross an agreed constraint or trade-off.

Tell the director what changed, which part of the original outcome still needs to be delivered,
and whether the problem comes from the chosen method. Compare extending it with the simplest
supported way to achieve the original outcome. Weigh each option’s remaining work and the
combined burden of all fixes, including operator time, maintenance, recovery and cleanup.
The director makes the same comparison before assigning a consequential correction of their
own and asks, **“Knowing this now, would we still choose this approach for the
original outcome and its expected use?”** The director decides within delegated authority.

Record the decision and reason once in the existing plan or execution log. The director amends
the governing epic or owning shared decision when scope, constraints or trade-offs change. Give
affected participants the revised epic and applicable context through the existing handoff
before dependent work resumes. Continue independent authorized work while the decision is pending.

## Runbook Change Execution

When an epic creates or materially changes durable runbooks, use
`../../agent-interface/reference/runbook-authoring-standard.md` before marking that epic complete.

Verify the changed runbook surface against the plan and standard:

- audience classification is explicit;
- required compact intention blocks are present;
- human-facing runbooks provide the user-visible flow, question pacing, and approval wording;
- agent-facing runbooks provide the concrete execution path, evidence, validation, and stop
  conditions;
- hybrid runbooks clearly separate user dialogue from agent-only execution;
- maintainer-facing runbooks preserve authority, evidence, rollback, and validation boundaries;
- approval gates recognize existing sufficient authority and use explicit wording for any
  uncovered effect or specific mandatory fresh confirmation;
- runbooks that can hit missing local tooling route generic environment blockers to
  `../../agent-interface/runbooks/handle-tooling-readiness.md`;
- module-specific install commands, version requirements, service authentication, and live
  preflight remain in module-owned guidance;
- broad package-manager, runtime, or local-tool setup guidance is not copied into multiple
  managed runbooks unless the active plan explicitly changes the shared tooling-readiness route;
- planned scope is honored without accidental retrofit of unrelated runbooks.

Fix gaps within the approved epic scope before completing the epic. If the fix requires a broader
runbook audit, durable format change, ownership change, or new authority decision, stop and amend
the plan instead of expanding execution ad hoc.

## Recipe-Maturity Execution

When an epic creates or materially changes durable operational recipes, route-selected recipes,
durable executable mechanics, expected markers, structured summary or blocker output, reusable
script assets, promoted recipe assets, or recipe validation expectations, use
`.codeheart/kit/docs/agent-interface/reference/operational-recipe-maturity.md` before marking
that epic complete.

When an epic creates or materially changes reusable script assets, first-script scaffolding,
script output contracts, script tests, script helper rules, or script-promotion review criteria,
use `.codeheart/kit/docs/agent-interface/reference/runbook-to-script-promotion-standard.md`
before marking that epic complete.

Verify the changed recipe surface against the plan and reference:

- target maturity state is named and reflected in the artifact;
- recipe metadata, validation tier, evidence shape, and blocker shape match the planned level;
- promotion destination or non-promotion decision is recorded;
- promoted assets have an owner, placement boundary, validation path, and discoverability route;
- runbooks remain the operator-facing entry point after promotion;
- domain blocker classes and concrete package layouts remain with the owning domain when they are
  outside the generic plan;
- approval, secrets, public-core, and external-state boundaries are preserved.

For reusable script assets, also verify:

- declared script asset role matches the planned role and the script-promotion standard;
- runbook caller exists and does not duplicate full script internals;
- script placement follows the owning area's convention;
- existing owner docs/tests are reused; add only missing first-script contract and validation;
- workflow dependencies, phase boundaries, and blocker ownership are documented when the asset is
  a workflow script;
- helpers are placed at the narrowest durable owner boundary and do not act as hidden runbook
  entrypoints;
- the owner area's `scripts/README.md` has a compact role index when that improves review
  clarity;
- output matches its actual caller; use common structured fields only when needed by that caller;
- output safety describes emitted-output behavior;
- managed-runner, CI, or cloud portability constraints are satisfied when the plan requires those
  execution contexts;
- proportional tests or fixtures prove the contract;
- script does not broaden approval or target scope;
- wrapper, package, CLI, or API promotion has repeated-use rationale.

Record recipe validation evidence in the execution log. Include fresh-agent executability review,
non-live tests, dry-run or preflight, and approval-gated live validation only where the plan and
approval class require them.

## Coherent Batches, Validation And Recovery

Accumulate a coherent implementation batch before broad validation. During iteration, inspect
changes and use cheap affected checks that can expose useful defects. Run required broader
native, integration, compatibility or performance coverage at the planned candidate boundary.
Do not run a full product suite merely because a document changed, a local commit was made or
work resumed. Unknown dependencies warrant investigation and wider checks when justified.

Keep evidence while its relevant source, artifacts, configuration, environment and target remain
applicable. Rerun checks invalidated by corrections; a plan/log-only update does not invalidate
unrelated behavior. Explain retained evidence and its limits in the existing log. A cheap pass
never proves an executable surface it did not exercise or substitutes for required release gates.

After interruption, read the plan for epic status and acceptance criteria. Read the sibling log
for evidence, pending review or decisions and any working list. Inspect current files, Git state,
outputs and pending operations, and preserve usable work. Classify a failure as code, test,
environment, authentication or billing before repair.
Use tooling readiness for local prerequisites and the service owner for login/access/cost issues.
For an uncertain external write, establish whether it happened before retrying. Continue safe
in-scope fixes; do not blindly retry broad suites, increase budgets or invent an auth service.

During implementation, at a coherent recoverable checkpoint before formal epic review, locally commit the task's own inspected and proportionately
validated changes. Use `../reference/planning-document-lifecycle.md` for explicit exceptions,
authorized pushes/PR updates and normal accepted merge. Establish publication once and reuse its
authority. Commit, publication, lifecycle, release and adoption remain separate states.

## Safe Defaults

Use a safe default without stopping only when all of these are true:

- the decision is local to the current epic;
- the decision is reversible or low blast radius;
- the decision follows existing repository, product, or runbook rules;
- the decision does not change ownership, security, product boundaries, release authority, or
  external governance;
- the decision is needed to satisfy the epic outcome.

Resolve new decisions outside the approved plan with the acceptance owner before changing:

- architecture or product boundaries;
- durable docs or code path conventions;
- security, secrets, customer data, or tenant data;
- cloud accounts, deployment targets, or external systems;
- public repository settings, tags, releases, or permissions;
- destructive cleanup outside the assignment workspace's established authority and preservation
  conditions;
- scope that later epics depend on.

## Per-Epic Flow

For each epic:

1. Read the full current epic and applicable inherited decisions under the governing epic
   handoff. Restate the outcome in practical terms.
2. Locate the affected area and identify the constraints, accepted trade-offs and validation gates.
3. Implement planned tasks, applying the Git action table in
   `../reference/planning-document-lifecycle.md` inside the loop: inspect relevant divergence at
   substantial starts/resumes, commit coherent progress, and publish useful checkpoints under
   covered authority. Preserve incomplete work before a planned pause; do not mark it accepted.
4. Carry out any additional low-risk work needed to meet the epic outcome.
5. Run the smallest validation set that proves the outcome.
6. For routing-bearing epics, run or verify the planned fresh low-context routing probe, or record
   why the probe is not applicable.
7. Record review pending in the plan and the evidence needed for the handoff in the log. Hand
   the coherent result to the commissioning agent's primary review at the planned checkpoint.
   Related epics may share one review. Include any selected independent review.
8. Fix in-scope material findings in the same assignment and return the corrections and affected
   evidence to the same reviewers.
9. Update existing checkboxes for completed and validated tasks. Mark the epic complete in the
   plan when validation and required review pass.
10. Update the execution log with material deviations, review evidence and any remaining decisions.
11. Reconcile the agreed commit/normal-push/PR state; this is not the first permitted checkpoint.
    Integrate independently usable accepted outcomes under covered authority and passing gates,
    or record the concrete blocker, owner and next resolving event. Keep later work active.
12. Send the named epic result, evidence, Git state and requested decision directly to the assigned
    director at required review, completion or genuine blocker. Retain the result and disclose any
    message rejection; best-effort reporting needs no watcher, heartbeat or busy polling.
13. At a required acceptance point, complete independent preparation then hand off for primary
    review. The receiving director continues through review and disposition under "Continue
    Through Handoffs" in `../../agent-interface/reference/agent-task-coordination.md`. A review
    checkpoint transfers responsibility; it does not require the user to restart the workflow.
    Continue dependent epic work once delegated acceptance arrives. Do not require a new task,
    release, PR or user authorization per epic.
14. Recap whether the epic intention and acceptance are achieved; keep the plan and any whole-plan
    goal incomplete while required release/adoption outcomes remain.

## Meaningful Review Checkpoints

The commissioning agent (the director or coordinator that commissioned the work) is the primary
reviewer and owns acceptance. At the planned coherent source checkpoint it examines the delivered
work and evidence directly, in proportion to risk, against:

- epic outcome and acceptance criteria;
- epic status and completed or incomplete checklist items, where present;
- validation evidence;
- execution-log state;
- scope boundaries and out-of-scope guardrails;
- delivered feature capability;
- discovery capability scope when the implementation plan references one;
- routing-standard adoption and probe evidence for routing-bearing epics;
- accidental future-epic work.

It may rely on competent existing evidence and targeted checks; it need not re-run every check or
repeat a complete review. Forwarding another agent's verdict without examining the work does not
discharge primary review. Closely related epics may share the checkpoint when declared in the
plan; keep them acceptance-pending until the review passes.

Compare delivered behavior with the approved epic and the decisions it inherits. Can the
intended operator complete a valid case within the agreed limits and trade-offs? Identify any
missing capability or material new condition, such as needing another person, a new permission
or an extra operating step. Judge authorized alternatives by the same outcome and binding
constraints.

Apply the governing epic handoff when commissioning acceptance or an independent exercise.
Point the reviewer to this section. A specialist reviewer can focus on the assigned question.

Apply [verification and additional review](../../agent-interface/reference/agent-task-coordination.md#verification-and-additional-review).
Keep required reviews and limit discretionary review to a specific question the agreed checks
leave open. Another full technical review is not required for every task. In an
authorship conflict, an agent checking its own implementation performs self-review and must
call it that, never independent review. The commissioning agent assesses the
additional reviewer's findings itself and still decides acceptance. Any tool can review another
tool's work directly; reviewing needs no extra account, model, relay or chat. Choose a separate
reviewer's model and reasoning from the user's or local approved choices, otherwise the
implementing agent's setup, unless the work is unusually high-risk. This default never dictates
the commissioning agent's own model.

For a correction, the reviewer gives the defect, the behavior to preserve and the proof required.
The same implementer chooses the repair. Material findings include failed acceptance criteria
and correctness, security or integrity defects the plan did not anticipate. Treat a material
new obligation as a finding when it lacks a governing requirement or a recorded decision by the
responsible director within their authority. A discretionary style preference alone warrants
neither a correction round nor a log entry.

Use the same reviewers for focused follow-up on corrections and their effects. Preserve valid
review evidence. Broaden review or use a different reviewer only for a material change,
independence issue, limitation or unresolved concern. Continue until the material findings are
resolved or a specific blocker is recorded. Apply "Corrections And Replanning" when a repair
requires a consequential change to the plan.

When a selected independent reviewer cannot be run, record why. The commissioning agent then
performs the strongest practical review itself, and the record says that no independent review
took place. Keep acceptance pending while a required review or material question remains open.

## Execution Log

Create or update a sibling execution log beside the implementation plan:

```text
<feature-slug>_implementation_doc.md
<feature-slug>_execution_log.md
```

For a plan bundle:

```text
<feature-slug>/
  <feature-slug>_implementation_doc.md
  <feature-slug>_execution_log.md
```

Create an execution log for goal-style implementation runs even when divergence is low.

## Execution Log Content

The execution log is a review surface, not a command transcript.

Log:

- material deviations and safe defaults that matter to review or resumption;
- any implementer working list needed for resume or handoff;
- validation substitutions or extensions;
- routing-standard adoption evidence and fresh low-context probe results for routing-bearing
  epics;
- review-gate rounds, findings, fixes, metrics, and accepted result;
- changed sequencing;
- corrected assumptions;
- meaningful plan wording changes caused by implementation reality;
- unresolved follow-ups.

Do not log:

- every command;
- routine file edits and decisions with no effect on acceptance or resumption;
- timestamp-only edits;
- formatting-only edits;
- a duplicate of the plan's status or checklist progress.

## Execution Log Shape

Keep the timestamp, creation date and plan link, then summarize outcomes, meaningful divergence,
validation and actual delivery state in prose or a compact table. Record the review scope, the
primary review and any additional review, material findings, corrections, reviewer continuity
and accepted result. Name residual limits and remaining owner decisions. Do not require separate metrics, duplicate evidence artifacts or a
command transcript; include timing or measured cost only when useful and actually known.

## Relationship To The Plan

The implementation plan is the canonical execution state. The execution log is the quick review
surface for divergence and evidence.

When the plan and log conflict:

- trust the implementation plan for current scope, constraints and trade-offs, lifecycle, epic
  status, acceptance criteria and any existing checklist state;
- use the execution log to understand the evidence, material deviations and pending decisions
  or next actions;
- correct the conflicting document before closing the epic or plan.

## Catalog And Visibility Hook

The implementation plan and execution log remain canonical execution state. On activation,
completion, supersession, archive, or user-requested material active-plan change:

1. update the canonical header/content and metadata chronology as applicable;
2. run `codeheart-operating-kit plans validate` and inspect `plans list`;
3. keep mixed/canonical `plan-register.md` frozen and avoid new pending-sync files;
4. follow `maintain-plan-register.md` only for legacy compatibility; and
5. use the bounded publication preflight above when the user requested activation or a material
   update to an active plan.

After a successful push, coordination visibility still depends on the next complete home refresh.
After push failure or before push, state that the checkpoint is local-only. Completion itself
does not authorize additional effects; execute covered PR, merge or release work under the existing
whole-plan grant and its required gates. Keep committed, pushed, PR opened, merged, released,
adopted and pilot-pending states distinct.

## Final User Summary

At the final handoff, apply "Close Or Retain" in
`../../agent-interface/reference/agent-task-coordination.md`. Report the temporary workspace's
state and dependencies to its closure owner, who removes it when the conditions and authority
hold or records the retention reason, owner and next resolving event. Include the safe refresh
or specific update blocker for the usual checkout. Do not confuse workspace removal with plan
archival or branch deletion.

After the full plan is achieved, summarize:

- overall divergence;
- epics completed;
- meaningful deltas by epic;
- safe defaults chosen;
- user decisions required;
- validation summary;
- open follow-ups;
- workspace disposition and usual-checkout update state.

Keep the final chat response concise. Do not paste the full execution log unless the user asks for
it.
