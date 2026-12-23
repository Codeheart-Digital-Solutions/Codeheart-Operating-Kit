Last updated: 2026-12-23T23:10:21Z (UTC)

# Agent Task Coordination

Use this generic reference to commission, review, report and hand over agent work. It applies
without a particular app or an Organization Home installation. Durable roles and work records own
identity; a task ID only locates an execution conversation.

## Tool Selection

Honor the assignment's explicit tool choice and applicable accepted preferences; otherwise
continue with the current tool. Work in Codex continues with Codex and work in Claude Code with
Claude Code, using that tool's own delegation and reporting surfaces. No second tool, account,
relay or coordination reference is needed, and installing the Kit never creates a chat by itself.

Mention cross-tool delegation only when the user asks or it is materially useful. A decline holds
for the current conversation or assignment unless the user agrees a wider scope. When the user
selects another tool's agent, follow `../runbooks/coordinate-cross-tool-task.md`; its tested
direction is a Codex coordinator commissioning Claude CLI sessions. Reverse execution is not yet
qualified.

## Whole-Plan Assignment

Commission one implementer for a coherent outcome, which may span the complete executable plan
and its ordered epics. Ask for an approach note only when it helps resolve a consequential
uncertainty. For a small change that fits the
[routine route](../../planning-workflows/runbooks/handle-routine-change.md), the assignment
itself can carry the direction. Before starting, record these facts in the existing plan or
assignment. Keep private locators in the proper audience's records.

- link to the owning plan or relevant Program section and to decisions the implementer needs.
  Name the owning project, repository and branch;
- selected workspace, closure owner and any covered workspace-removal authority, following
  "Assignment Workspaces" below;
- intended outcome, ordered epics, constraints, non-goals and acceptance evidence;
- execution authority, coherent commit/normal-push/PR checkpoints during work, independently
  usable integration outcomes and their dependencies, and final delivery boundary;
- for repository adoption, named default/integration branches plus worktrees to reconcile, any
  held-ancestry publication limits, and covered final record publication;
- acceptance owner (the director), delegated decisions and required review points;
- who merges, releases or adopts, which effects are included, delegated or reserved, and the
  action-time inputs and gates still required;
- explicit report-back instruction and the commissioning task's execution locator.

Before assigning work on an epic, including corrections, apply the
[strategy guidance](../../planning-workflows/runbooks/draft-implementation-plan.md#section-2---strategy)
to consequential choices, including the director’s own proposal. Would a simpler way to
achieve the original epic’s outcome within its binding constraints remain eligible under this
assignment? If the assignment excludes it, explain which governing requirement or authorized
architectural decision justifies that exclusion. A narrower brief cannot make a preference
mandatory. Before requiring a method, cite the governing requirement or the responsible
director’s authorized decision and rationale in the plan or execution log.

Before building a method that changes who can operate or adds a condition for proceeding
beyond the agreed acceptance criteria, cite the applicable requirement or return the choice
to the director. The implementer chooses ordinary tests of existing criteria.

A reviewed draft is not an execution request. An activation-only request grants the bounded
plan-checkpoint effects documented in planning workflows. A request to execute the whole plan
covers the implementation, validation, coherent commits, normal pushes and PR creation/updates
specified by that plan. Name the finish line: reviewed branch, merged main, released product or
adopted consumer. Never infer unspecified final effects from CI success or from an epic finishing.

Reuse authority while its target, scope and limits still apply. A specific mandatory confirmation,
exact-effect binding, signing/audience condition, security boundary or tool-enforced gate remains
binding. Determine whether the existing grant satisfies the actual contract before asking again.
Do not fabricate approval references or treat another rollout's approval as current authority.

When the repository uses a role profile, check once at commissioning that the approved profile
covers the intended local work in the assigned repository. Reuse it for covered work and
corrections without listing those ordinary commands per task. Identify separately authorized
external effects. Name individual commands when their identity matters to safety or correctness.
Recheck coverage if the profile, scope or target changes. The policy owner controls profile
changes. For explicit cross-tool profiles see
[Permission Profiles](cross-tool-coordination-contract.md#permission-profiles).

If a tool denies an operation, stop it and its dependents, and report what is blocked. Respect
the denial across commands, tools, identities and agents. Continue independent authorized work.

Use an assignment such as:

```text
Deliver <coherent outcome> in <owning project/repository> on <branch> through <ordered epics>.
Before choosing an approach, open and read <exact full current epic(s)> and <applicable
plan or Program decisions>. Your role covers <assigned work within that scope>. Choose local
design, tests and repairs within the agreed limits and trade-offs. You may vary the proposed
method within your authority. Return material changes to the director before affected work proceeds.
Use the approved <role/repository profile> for covered work. The approved effects are
<named Git and external effects>. Use <workspace>, with <owner> responsible for closure.
The finish line is <reviewed branch / merged main / released and adopted product>.
<Director role> accepts the first epic and final candidate; <owner> performs the
explicitly covered integration effects after <required checks and exact inputs>.
Send a concise direct message to <commissioning task locator> at required epic review,
completion, genuine blocker or material scope issue. Include Plan/epic names, outcome,
evidence, commit/branch/PR state and the decision or next action needed from the director.
Preserve the result and disclose failed message delivery. Do not add a watcher.
```

Fill the placeholders with real authorized scope before commissioning. Do not copy the example as
approval evidence. Keep consumer facts out of reusable public guidance.

### Governing Epic At Handoff

Use the existing assignment or handoff to give each participant the full current epic and
applicable inherited plan or Program decisions. This applies to downstream implementers, corrections,
reviewers, independent operators and recovery owners. Give them the complete approved text or an
accessible reference to the exact revision and section. The recipient reads the full epic and
applicable decisions before choosing an approach. A summary, a task list or an unopened link
leaves this step incomplete. When a reference is inaccessible, provide the full approved text
through an authorized surface.

On reassignment or resumption after a material change, give affected participants the current epic
and governing context before dependent work proceeds. Role instructions may narrow the participant's
duties within the epic. If they would expand scope or override an accepted trade-off, return the
decision to the responsible director to settle in the governing source within their authority.
Preserve existing access
and independence boundaries when providing context. Give an independent reviewer or operator the
governing requirements and the inputs permitted for their role. If the full governing context
cannot be shared within those boundaries, return the affected assignment to its director.

## Assignment Workspaces

A temporary workspace belongs to an assignment; deciding its disposition is part of finishing
that assignment. These rules cover linked Git worktrees and independent clones, for whole-plan
execution and routine changes alike. They introduce no registry, cleanup service or new settings
schema.

### Select And Locate

- Standing coordinators and directors normally use the usual checkout for discussion, reading,
  review and coordinated drafting, on the repository's default branch (for example,
  `main`). A standing role does not need a permanent worktree. Use a temporary publication
  worktree when a publication branch would disturb ongoing work in the shared checkout; apply
  "Close Or Retain" below afterwards.
- Use an isolated workspace for an implementation assignment, concurrent editing, or a different
  branch that would disturb other chats. A small sequential change may use the usual checkout
  when its files and branch can be changed without disrupting anyone else. Coordinate one writer
  per checkout; do not switch a shared checkout's branch underneath dependent chats or processes.
- Inspect existing workspaces first, including recorded clone paths, and reuse a suitable one for
  the same assignment. Independent clones do not appear in `git worktree list`. A new epic or
  review alone does not require another workspace. Prefer linked worktrees; record a concrete
  reason for an independent clone, such as an isolated comparison experiment.
- For manually created workspaces, use the repository's or user's chosen workspace root, outside
  the usual checkout and other repository checkouts. A readable convention is
  `Workspaces/<repository>/<assignment>/`; a date prefix is optional. Reuse an existing local
  convention, or select a suitable sibling location and state it when none exists. Keep actual
  machine paths in ignored local settings or local assignment evidence. This is a guidance
  preference, not a new Kit configuration key or a requirement to create a coordination reference.
- App-managed workspaces stay in their supported locations and use the app's lifecycle tools.
  Do not move them solely to match the manual convention. Existing workspaces do not need a
  relocation merely to adopt this guidance.

Record the workspace kind, repository/branch and closure owner in the existing assignment or
execution record; keep its exact local path in the appropriate local evidence. The commissioning
agent owns closure by default; for undelegated work, the agent doing the work owns that step.
Establish whether the actual grant covers removing this assignment's exact temporary workspace
after the conditions below hold. Reuse sufficient authority without asking again; the record
does not create authority. Separate branch deletion, other workspaces, force operations and
unexpected unique material are outside that bounded removal grant. For an independent clone,
covered removal includes its local Git store only after the preservation checks below; it never
authorizes deleting branches in another repository or on a remote. Tool-enforced gates still apply.

While working, place deliverables intended to outlast the assignment in their lasting home: a
committed record, an agreed document folder or the shared evidence location. Standing chats,
shared helpers and their sole configuration must not depend on a temporary assignment workspace.

### Close Or Retain

At final handoff, the implementer reports the workspace's branch/commit state, useful untracked
or ignored material and any dependent sessions or processes. The closure owner verifies:

1. The outcome is accepted and integrated, or explicitly superseded or cancelled with useful work
   preserved.
   Required release, adoption, review and follow-up work is finished or transferred to a named
   owner with a usable workspace; a merged PR alone does not establish this.
2. Unique commits, unfinished changes, documents and useful untracked or ignored evidence have
   a verified durable or recoverable home outside the workspace. Inspect ignored files as well
   as Git status. Regenerable build outputs need no routine backup.
   A linked worktree's retained branch keeps its commits in the shared Git store. An independent
   clone has its own Git store, which removal also deletes: first verify that its unique commits
   and required branches are preserved in a remote under covered publication authority, a Git
   bundle or another repository outside the clone.
3. No running process, continuing chat, active report-back destination or shared tool still
   depends on the folder. Retain the workspace until those dependencies are resolved, using a
   supported chat handoff under its own authority where needed. Chat archival requires its own
   applicable authority; a workspace-removal grant does not authorize it. Preserve conversation
   continuity and inspect any coupled removal effects before an authorized handoff or archival.
   An idle chat alone is not proof of independence.
4. Removal is covered by applicable authority. Remove a linked or app-managed worktree through
   its supported Git or app operation without overriding safety checks. For an independent clone,
   remove exactly the identified clone folder and its contents only after condition 2 is verified.
   Inspect any coupled branch or chat effects first. Preserve a linked worktree's branch unless
   its deletion is separately covered; for a clone, preserve the verified copy of its required
   branches and commits under condition 2. Never remove the usual checkout as assignment cleanup.
   Run manual removal from outside the target after your own continuing session no longer depends
   on it; otherwise use a supported app lifecycle route or retain it for another owner to close.

Record the result as removed or retained. For retention, one line in the existing record gives
the reason, responsible owner and next resolving event; no expiry timer or watcher is required.
If preservation or removal fails, retain the workspace and report the specific blocker. Report
delivery completion and workspace disposition separately.

After integration, refresh the responsible agent's usual checkout by fast-forward only when its
branch and dependent sessions permit and existing local work is preserved. If this is not safe or
possible, report the divergence or collision and next owner; do not reset, switch a shared branch,
or stash unrelated changes merely to complete closure.

## Native Goal By Default

Executing an approved implementation plan uses the implementing tool's native goal mode by
default, for Codex and Claude Code alike. This applies to complete implementation assignments,
not routine changes, discovery, consultation or review. Honor an explicit user opt-out.

Commission the goal together with the execution grant: concrete objective, agreed finish line or
phase handoff, constraints, review points and report-back. Carry the actual user authority,
including an accepted standing goal preference. Installing the Kit is not consent that overrides
a host's explicit-authorization requirement; resolve any missing goal authority in the same
commissioning decision, not again at every epic or routine continuation.

Activate through the tool's supported mechanism and confirm it from observable status or
evaluator evidence; a prompt mentioning `/goal` is not proof. Aim each goal at a real handoff,
such as source review, so required review or a genuine blocker returns control with original
evidence instead of spinning. A goal ending at a checkpoint, a process exit or an evaluator
verdict is not plan completion. After delegated acceptance, continue with the tool's supported
continuation for the next phase. If activation is unavailable or cannot be verified, say so and
continue only under authorized ordinary execution; never claim a goal is active. Goals add no
permissions, notification channel or scheduler. Tool details: `codex-task-operations.md` and
`claude-code-task-operations.md`.

## Execute And Review

Follow `../../planning-workflows/runbooks/execute-implementation-plan.md`. Work under a plan
belongs to its named epic and outcome. Handle necessary in-scope corrections in the same
assignment. A finding gives the implementer the defect, behavior to preserve and evidence to
return. The implementer chooses the repair. For example, "A retry after a lost response can
submit twice. Preserve one submission per request and show the regression test."

The implementer and director reconsider the approach when a consequential planning assumption
fails or fixes together materially change it. Before revising an approach or commissioning
another correction, would you still choose it to achieve the original outcome, knowing all
remaining work, operator time, recovery and cleanup? Use the execution runbook's
[replanning check](../../planning-workflows/runbooks/execute-implementation-plan.md#corrections-and-replanning)
before proceeding with affected work. A genuinely separate routine repair follows
`../../planning-workflows/runbooks/handle-routine-change.md` and retains a visible relationship
to affected work.

Use local commits for coherent recoverable progress before formal acceptance, after proportionate
inspection and checks. Preserve incomplete progress before pauses and inspect relevant target
changes on substantial starts/resumes. Follow
`../../planning-workflows/reference/planning-document-lifecycle.md` for exceptions, authorized
publication and accepted PR integration; a published draft remains independent of execution
authority. Do not create a review or approval layer per commit.

### Verification And Additional Review

The commissioning agent is the primary reviewer and owns acceptance. At the planned meaningful
checkpoint, combining related epics when declared, it examines the delivered work against the
intended outcome, scope and validation evidence, in proportion to risk. It may rely on competent
existing evidence and targeted checks. Forwarding another agent's verdict without examining the
work is not a review. The commissioning agent assesses any additional findings itself.

An automated check can provide independent evidence by observing the actual result separately
from the request. Once the agreed checks and required reviews for a step pass, proceed within
scope. Investigate differences only until you can tell whether they affect the outcome,
authority or agreed limits. Pause affected work if required evidence is missing or material
effects remain uncertain.

Keep all reviewers and independence requirements set by the user, assignment or a binding gate.
Obtain independent review if the commissioning agent took a substantive part in writing the
document or implementing the change under review. Checking one's own implementation is
self-review, never independent review.

**Discretionary review.** Prefer the simplest existing check that can reliably resolve the
question. Request an additional reviewer only when that check leaves a material uncertainty
that the reviewer can resolve.

Be able to explain in one sentence what specifically could go wrong, what the agreed checks
leave open and what another reviewer could establish. This is a judgment test requiring no
new form, reporting step or approval. Limit that review to the open question. Reuse valid
evidence and stop rechecking once the question is settled.

Review is tool-neutral. For example, a Codex director can review a Claude implementer's work
directly, and same-tool work is equally valid, with no extra account, model, relay or chat.
Keep the same reviewers for corrections. Apply the same rule before broadening a review for
a material change, independence issue, limitation or unresolved concern.

Retain applicable validation through corrections and interruptions and rerun
invalidated checks, with full coverage at the required coherent candidate boundary. Choose PR boundaries around usable accepted outcomes: update one coherent PR or integrate several
independent outcomes during a longer plan. Do not create a task, release or PR per checklist item.
Integrate ready work under covered authority and passing gates, or record a concrete reason,
owner and next resolving event in the existing record. When the
assignment requires director acceptance, report the coherent result to that director and hand off
for review. Do independent preparation that does not depend on the decision. Continue dependent
work when acceptance arrives. The director can request in-scope corrections and authorize the next
epic within its delegated mandate.

When an additional reviewer reports on consequential work, the coordinator reads the original
response and reports its locator,
core findings and significance, its own assessment including disagreement, recommended
disposition, verdict and residual uncertainty; a bare "review passed" is not enough. During
discovery, planning or discussion, report before incorporating findings and wait for the user
unless an explicit delegation covers the correction cycle; see
`../../planning-workflows/runbooks/review-planning-document.md`. Routine review corrections during
authorized implementation stay within the existing grant.

### Delegated Decisions And Escalation

Agree the outcome, scope, limits, recovery options and reserved decisions once. The assigned
owner decides and acts within those bounds. The commissioning agent leaves delegated decisions
with that owner. Clarify recurring ambiguity at its source.

A surprise, failed check, request for advice or safety stop does not by itself require higher
approval. Respect required stops, reconcile or recover within authority and continue unaffected
authorized work. Report blockers as required. Contain urgent threats within authority and send
required incident notifications immediately.

Escalate only when a decision exceeds the mandate, a required approval is outstanding or
authorized recovery cannot resolve a material risk. Escalate before protection lapses. In the
existing message to the authorized decision-maker, identify the decision, the boundary and
your recommendation.

## Continue Through Handoffs

During authorized implementation, receiving a handoff transfers the next action to the
coordinator. Continue through primary review, assessment of any additional review, in-scope
correction dispatch, acceptance and the next authorized phase. Acknowledging the handoff or
reporting progress does not discharge that responsibility. End at the agreed finish line, an
explicit user pause, a genuine blocker, or a pending external dependency with a supported
continuation route. Keep required acceptance and authority boundaries in force.

Keep the coordinator available for user discussion while delegated work continues. Discussion
and status questions do not by themselves pause the assignment: answer briefly, then continue
authorized work. Honor explicit pause instructions. When discussion raises an unresolved decision
that could change ongoing work, hold the affected actions and coordinate any necessary pause of
affected delegated work; unrelated authorized work may continue. A handoff received during the
discussion remains the coordinator's responsibility. Distinguish what was happening when a
status question arrived from actions taken afterward.

## Report And Orient

At starts, meaningful transitions and completion, state the actual phase: discovery, plan amendment,
implementation within a named epic, or a separate routine repair. Name the outcome and next actor.
Use readable plan, epic, role and task names first; add stable IDs when needed to locate them.
Explain a new abbreviation on first use.

Report directly through the supported task-message surface when the assignment authorizes the
recipient and payload. Include the owning plan or Program section, relevant decisions, result,
evidence, Git state and requested director action. The director can remain available for
discussion while the implementer works. Best-effort report-back is sufficient. If the tool
rejects delivery, retain the result in the existing record and final response and report the
failed delivery. Do not claim receipt or bypass the rejection.

Use supported completion notifications or bounded waits for the current dependency. Do not assume
that a completed worker will restart an idle coordinator; follow the host-specific waiting
guidance in `codex-task-operations.md` when using Codex. This requires no continuous watching,
busy polling, scheduler, cron, heartbeat, retry service, callback framework or additional tracking
document. A sent review request is not acceptance. A native implementation goal supports the same
plan but adds neither authority nor automatic cross-task notifications.

Describe actual delivery facts separately: uncommitted, committed, pushed, PR opened, merged,
released, adopted on each named branch, worktree-reconciled, and pilot-pending. Local installed
health and a published adoption branch do not establish default-branch rollout. An adoption commit
on held product ancestry may remain local with its owner/resumption exception recorded. Do not call a branch push a released product or claim that
technical validation proves a user's real-use experience.

## Naming, Handover And Archival

Recommend `[Role] Subject — Outcome` for bounded tasks and `[Role] Subject` for standing
responsibilities. Follow consumer naming conventions where present. Consumer-owned policy decides
model preferences; this reference introduces no role schema or model-routing engine.

Before archiving, accept the result or transfer unfinished work to a named owner with its current
state, evidence, remaining actions and required authority. Preserve durable context in the owning
record. Check active descendants and dependent assignments: transfer their report/review destination
or retain the parent until they have a reachable owner. Do not leave active work reporting to an
unavailable acceptance owner.

UI archival, organizational lifecycle and deletion/worktree cleanup are separate decisions, even
when an app couples some effects. Inspect actual app behavior and preserve required work before
archival. Archiving a conversation does not itself close a role or plan. Deletion and destructive
cleanup require their own applicable authority and preservation checks; the bounded authority
established under "Assignment Workspaces" can cover that exact removal without another approval.
For optional tool-specific
surfaces and worktree consequences, read `codex-task-operations.md` for Codex or
`claude-code-task-operations.md` for Claude Code. For commissioning another tool's agent, use
`../runbooks/coordinate-cross-tool-task.md` and `cross-tool-coordination-contract.md`.
