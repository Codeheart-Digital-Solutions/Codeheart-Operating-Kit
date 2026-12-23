Last updated: 2026-12-23T23:12:59Z (UTC)

# Codeheart Operating Kit Release Notes

## v0.1.48 Release Notes

Use the simplest reliable check to verify a result. Automated checks can provide
independent evidence. Ask for a discretionary reviewer only when a material
uncertainty remains that the reviewer can resolve. Focus on that question and
reuse valid evidence. Primary review, authorship safeguards and required
independent reviews still apply.

Assigned owners decide and recover within agreed limits. A failed check can
require a safety stop without requiring higher approval. Escalate decisions
outside the assignment, outstanding approvals and risks beyond authorized
recovery. Urgent containment and incident notification still apply.

### Impact And Adoption

This instruction-only patch updates Agent Interface and Planning Workflows.
No migration is needed. Upgrade with `upgrade --version 0.1.48 --yes`.
The macOS universal and Windows x64 packs retain the unsigned, unnotarized
internal/prototype distribution boundary with HTTPS and SHA-256 verification.

## v0.1.47 Release Notes

For each new or materially revised epic, explain the proposed approach and why it fits.
Check what supported capabilities can already do. Before adding machinery, show the gap
and weigh the full effort against the intended outcome. A sentence may cover a simple
choice. Use concrete tasks where they clarify delivery or dependencies.

At handoff and during corrections, consider whether a simpler method could still meet
the original epic’s outcome and binding constraints. Explain any requirement or authorized
architectural decision that rules it out. Keep ordinary engineering choices with the
implementer and return material changes to the director.

### Impact And Adoption

This instruction-only patch updates Planning Workflows and Agent Interface guidance.
Existing plans need no conversion. Upgrade with `upgrade --version 0.1.47 --yes`.
The macOS universal and Windows x64 packs retain the unsigned, unnotarized
internal/prototype distribution boundary with HTTPS and SHA-256 verification.

## v0.1.46 Release Notes

New and materially revised epics include **Constraints and trade-offs**. Record the hard limits,
accepted disadvantages and preferences that affect delivery, including the effect of inherited
decisions. Where it affects when work can begin, distinguish entry conditions from later
acceptance checks.

Use the existing handoff to give everyone doing part of an epic its full current text and the
applicable inherited decisions. This includes reviewers, independent operators and recovery
owners. An exact accessible reference works when the recipient opens and reads it. Carry any
material revision to affected participants before dependent work resumes.

### Impact And Adoption

This instruction-only patch updates managed Planning Workflows and Agent Interface guidance.
Existing plans retain their format. Upgrade through the supported
`upgrade --version 0.1.46 --yes` command. The macOS universal and Windows x64 packs use the
established unsigned, unnotarized internal/prototype distribution with HTTPS and SHA-256
verification.

## v0.1.45 Release Notes

Implementation plan authors now include an **Out of scope** section in each epic. State the
stopping point and identify foreseeable expansions of the approach that would require a
separate decision. A simple handoff is sufficient for a straightforward epic. The drafting
quality check and planning review both ask whether an implementer can recognize when a proposed
method would cross the boundary. The drafting guide links to the existing execution rule for
corrections and replanning.

### Impact And Adoption

This instruction-only patch updates two Planning Workflows runbooks. Existing plans retain their
format. Upgrade through the supported `upgrade --version 0.1.45 --yes` command.
The macOS universal and Windows x64 packs use the established unsigned, unnotarized
internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.44 Release Notes

The Runbook Authoring Standard now walks authors through defining the outcome, gathering inputs
and approvals, writing the procedure, and checking it from the operator’s perspective. It explains
how to reuse existing authorization and what evidence permits recovery after an uncertain action.

The fresh-operator test asks whether the operator can complete a supported case and verify its
outcome within their authority. Specify an exact command or sequence when correctness, safety,
or recovery depends on it. Where several techniques work, identify the operator’s choices and
how to verify the result. Add a short linked outline when operators are likely to enter or
resume a long runbook midway.

### Impact And Adoption

This instruction-only patch updates the existing Agent Interface reference. Existing runbooks
can keep their format. Upgrade through the supported `upgrade --version 0.1.44 --yes` command.
The macOS universal and Windows x64 packs use the established unsigned, unnotarized
internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.43 Release Notes

Implementation plans now state each epic’s scope and explain exclusions that could change what
the implementer builds or operates. Use a checkbox for each distinct deliverable or required
checkpoint when drafting. A verifiable checkbox can also serve as its acceptance criterion.

The execution guide keeps ordinary debugging with the implementer and describes when a growing
correction needs a director decision. The planning review guide checks whether a fresh reader
can identify the deliverables, recognize completion and locate the boundary of each epic.

### Impact And Adoption

This instruction-only patch updates three existing Planning Workflows runbooks. Existing plans
can keep their current format. Upgrade through the supported `upgrade --version 0.1.43 --yes`
command. The macOS universal and Windows x64 packs use the established unsigned, unnotarized
internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.42 Release Notes

The Planning Workflows guide defines a proportionate approach by weighing the whole effort a
method demands against the outcome it serves. Include the work to build, operate, recover,
maintain and clean up, along with operator waiting, coordination and retries. Weigh those
costs against what could be lost, how long the result must last, and how often it will be used
or reused.

The discovery, planning and execution guides link to that definition from the passages where
they establish the facts, record the choice and return methods outside the agreed limits to
the director.

### Impact And Adoption

This instruction-only change uses existing managed planning-workflow targets. Adopt through
the supported `upgrade --version 0.1.42 --yes` workflow and verify installed health and the
affected guides. The macOS universal and Windows x64 packs use the existing unsigned,
unnotarized internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.41 Release Notes

This release carries operating requirements from discovery into implementation and review.
Use the existing discovery handoff and implementation strategy to identify who will rely on
the result, what must remain usable, and the acceptable effort during normal operation and
recovery. An inherited decision can be linked from the plan.

- State the failure a consequential safeguard must prevent and the simplest observation that
  proves it works. Check whether the intended operator can complete a valid case and whether
  a simpler supported check covers the same failure at substantially lower cost.
- Before building a method that would change who can operate or materially increase their
  work, check the governing decision. Return unsupported obligations or conflicts to the
  director with the full operating and recovery costs. Ordinary implementation choices and
  tests can proceed within the agreed limits.
- At acceptance, compare delivered behavior against the approved epic and handoff for missing
  capabilities and material new obligations. An additional obligation requires a governing
  requirement or a recorded decision by the responsible director within their authority.

### Impact And Adoption

These instruction changes use existing planning-workflow and agent-interface targets. Adopt
through the supported `upgrade --version 0.1.41 --yes` workflow and verify installed health and
the affected guides. The macOS universal and Windows x64 packs use the existing unsigned,
unnotarized internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.40 Release Notes

Directors commission a coherent outcome with a chosen approach, acceptance evidence and
operating limits. Plan authors can omit file trees, file lists and checklists when those details
do not affect the work. The plan records each epic's status, and the sibling execution log
supports review and resumption.

- Implementers choose local design, tests and in-scope corrections. An invalidated consequential
  assumption or a series of fixes that changes the approach returns to the director before
  dependent work proceeds.
- At commissioning, check an approved role and repository profile once for covered work. The
  assignment still governs any added external permissions and their use. A denied operation
  and its dependents stop while independent authorized work can continue.
- Coordinators continue through review and disposition after handoff. For cross-tool relay
  assignments, independent work uses distinct transport workers, and status follows the matching
  invocation and delivery evidence.

### Impact And Adoption

These instruction changes use existing managed planning-workflow and agent-interface targets.
Existing plans can keep their headings and checkboxes. Adopt through the supported
`upgrade --version 0.1.40 --yes` workflow, then verify installed health and the relevant routes.
The macOS universal and Windows x64 packs use the existing unsigned, unnotarized
internal/prototype distribution with HTTPS and SHA-256 verification.

## v0.1.39 Release Notes

Cross-tool relays forward the helper's prepared notice through one reviewed managed workflow
instead of retyping message arguments, receipts or delivery status. A relay that rebuilt the
native send call by hand could pass the wrong recipient key, and the coordinator then received
no notice; the workflow prevents this and keeps truthful evidence.

### Impact And Adoption

- New managed workflow script `.codeheart/kit/docs/agent-interface/scripts/forward-prepared-message.js`
  (additive file under the existing agent-interface target).
  - A Codex relay runs it explicitly through the loader in
    `reference/cross-tool-coordination-contract.md`, inside the Codex JavaScript tool-execution
    runtime with the native send and shell tools injected. Nothing runs it on install, repair,
    sync or upgrade.
  - Consumers need no Node runtime, new command, service or scaffold.
- Executable coordination and external-action change (`security or safety policy change`):
  - The workflow binds the helper outcome to the authorized assignment, attempt, state root and
    destination, and checks the records with byte-counted reads before sending.
  - It claims the attempt atomically and passes the parsed message object unchanged to the send
    tool exactly once.
  - It keeps the native receipt and records a receipt-derived status through the existing
    `coordination record-delivery`.
  - Only the observed minimal success counts as `sent`. Only the exact known invalid-arguments
    error counts as `rejected`, and it is followed by one compact failure notice. Any other result
    is `uncertain`, with no notice, resend or alternative tool; this includes permission refusals
    and unfamiliar or conflicting fields.
  - An existing claim or terminal record refuses re-entry. Nothing is replayed, and the workflow
    makes no exactly-once claim.
- Fallback notices are sent at most once per invocation, with their receipt kept in a private
  sidecar below `<state_root>/forwarder-receipts/`. They never touch `attempts/`.
- Relay dispatch changes:
  - The hybrid runbook's dispatch envelope now runs the loader.
  - Relays must not read, retype or send message arguments themselves, or run `record-delivery`
    for a forwarded attempt.
  - A result whose `next_owner` is `relay` is reported unchanged.
- Validator change: public-core hygiene also scans `.js` and `.cjs` files.
- Compatibility: the helper's Go source and record formats are unchanged, so a verified helper
  that already provides `coordination record-delivery` remains usable. Attempts commissioned
  before adoption keep their original dispatch instructions; there is no mid-flight migration.
- Adoption: upgrade through the supported lifecycle to v0.1.39. Then update the coordination home's
  relay dispatch instructions to the loader, and confirm the installed script exists before
  commissioning new attempts.
- Live chat-host support remains the Codex desktop relay on macOS. Windows x64 receives the
  managed files and installer evidence, but not chat-host qualification.
- macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience are unchanged.

## v0.1.38 Release Notes

Shared director and coordinator checkouts normally stay on the repository's default branch.
Use a temporary publication worktree when a publication branch would disturb ongoing work in
that shared checkout, and apply the existing closure rules afterwards.

### Impact And Adoption

- `instruction-only change`: clarifies the existing agent-interface workspace guidance.
- The one-writer rule, safe sequential changes and protection of existing work remain in place.
  This guidance does not instruct agents to force a branch change in an occupied checkout.
- No CLI, schema, installer, permission setting or consumer-owned placement changes; no migration.
- Upgrade through the supported lifecycle to v0.1.38 to refresh the managed coordination route.
- macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience are unchanged.

## v0.1.37 Release Notes

Assignment workspaces now have a clear selection and closure owner. Standing coordination normally
uses the usual checkout; implementation and concurrent changes use suitable isolated workspaces
that can be reused across epics. The same guidance covers routine changes and independent clones.

### Impact And Adoption

- `instruction-only change`: existing agent-interface and planning-workflow guidance now routes
  workspace selection, readable manual locations, coordinated writers and final disposition.
  App-managed locations remain supported; no existing workspace must move to adopt these rules.
- Reviewed cleanup-safety clarification: commission bounded removal authority, preserve unique
  work and useful ignored files, resolve chat/process dependencies, and report removal or a
  retention reason, owner and next event. Chat archival and separate branch deletion keep their
  own authority. A clone's required Git history must survive in a verified copy outside it.
- The root `AGENTS.md` managed route label becomes "Agent assignment, workspaces and closure".
  Upgrade refreshes that managed block while preserving repository-owned instructions.
- No CLI behavior, schema, installer behavior, consumer-owned file placement or permission
  setting changes. No workspace registry, background cleanup, new mandatory configuration or
  migration is introduced. Machine-specific workspace roots remain local preferences.
- Upgrade through the supported lifecycle to v0.1.37 and verify the installed route and health.
  Release notes and the changed managed guidance are the adoption instructions; existing local
  documents and unfinished work remain preserved.
- macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience are unchanged.

## v0.1.36 Release Notes

The cross-tool coordination helper no longer loses evidence when a Claude CLI run emits more than
one result record, for example a substantive reply or a failure followed by a background-task
completion. The guidance adds an optional explicit-permission profile and makes the relay's
helper path and message handling unambiguous.

### Impact And Adoption

- Helper record change, additive (`coordination invoke-claude`):
  - Every result record before the last is listed in a new optional `earlier_results` list in
    `attempt.json`, with its line, `subtype`, `is_error` and, for a text reply, a locator in the
    existing shape.
  - Earlier records marked as errors or not `success` are named in `detail` and the coordinator
    message, even without text and even when a later record succeeds.
  - Permission denials are gathered from every result record; a repeated tool use ID counts once.
  - The last record stays the final reply, so `response` and `response_captured` keep their
    meaning. Usage, cost, duration and turn count come from the last result record only and are
    not summed.
  - No migration is needed. Readers that ignore unknown fields are unaffected, and
    `permission_denials` may hold more entries for runs with several result records.
- v0.1.35 limitation: its helper keeps only the last result record, so an earlier reply, failure
  or denial can be missing from `attempt.json` and the message. Until you upgrade, read
  `stdout.jsonl` directly whenever it holds more than one `type: result` line.
- `instruction-only change`, agent-interface guidance:
  - **Explicit permissions:** an optional `dontAsk` profile with explicitly listed development
    and GitHub commands. `dontAsk` denies actions that would otherwise prompt; allowed actions
    still run, and a denial returns to the agent. The illustrative deny examples are not
    exhaustive; branch protection and delivery gates stay authoritative.
  - **Profile decisions:** choosing or changing a profile is the policy owner's explicit,
    recorded decision before work resumes; agents never switch profiles to get past their own
    denial. Command patterns are workflow control, not operating-system isolation. Nothing is
    installed in local or global permission settings.
  - **Working directory:** start or resume a session in the repository it changes. A command
    that changes directory and then runs Git is evaluated separately.
  - **Helper path:** the coordinator verifies its selected Operating Kit helper supports
    `coordination` and gives the relay that exact path for `invoke-claude` and `record-delivery`.
    A `PATH` lookup can resolve an older helper.
  - **Message file:** `message_file` is a path to read and parse, not a send-tool argument; its
    `threadId`, `hostId` and `prompt` values are passed unchanged. An undeliverable notice is
    reported as an explicit error, and a status visible only to a native parent is not a
    successful report-back.
  - The reference starter's local settings row also holds the helper path.
- Upgrade through the supported lifecycle to v0.1.36, then verify the installed version and
  routes. If a newer CLI reports a pristine older installation as partial, start the upgrade with
  the verified published CLI matching the installed version. Consumer-owned references and local
  settings are preserved.
- macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience are unchanged.

## v0.1.35 Release Notes

A Codex coordinator can now commission Claude CLI advisors, implementers or reviewers through an
independent relay, stay available to the user and receive the original question or reply after
yielding. Native current-tool work stays the default: no second tool, account, relay or
coordination reference is needed. Approved implementation plans now run under the implementing
tool's native goal by default, the commissioning agent is the primary reviewer, and first-run
onboarding no longer prescribes a model or Full access.

### Impact And Adoption

- `instruction-only change`: new managed `runbooks/coordinate-cross-tool-task.md`,
  `reference/cross-tool-coordination-contract.md` and the opt-in starter
  `templates/agent-coordination-reference.md` under `.codeheart/kit/docs/agent-interface/`.
  Generic task coordination, both tool guides and the planning execute, draft and review runbooks
  carry the native-tool default, native implementation goals by default, report-before-amendment
  for discussion-stage reviews, and the commissioning agent as primary reviewer. Additional
  independent review is selected for complexity, risk, authorship or a binding gate.
- Additive CLI: `codeheart-operating-kit coordination invoke-claude | record-delivery |
  release-lock`.
  - Launches one coordinator-prepared Claude CLI request without a shell, with the brief on
    stdin and output written directly to an ignored attempt directory.
  - Refuses replays and a second writer on the same session, and records truthful outcomes and
    permission denials.
  - Writes native send-message arguments and a pending delivery record for every outcome after
    an attempt is created.
  - Releases a retained session lock only after verified process exit.
  - It never retries, interprets results, messages another tool or changes permissions.
- Changed `onboard` output: chat and settings setup keep the user's model, reasoning, speed and
  permission choices. The Operating Kit does not require Full access.
- `security or safety policy change`: the guidance includes an example invocation-scoped
  permission profile allowing ordinary task-repository pull-request merges. Defaults and
  explicit ask/deny rules remain; workflow still checks authority, review, CI and candidate
  identity. The helper refuses `bypassPermissions`. A real denial is returned unchanged and is
  never routed through another agent. The example is not an installed setting.
- The consumer reference `docs/repo/reference/agent-coordination.md` is created only by guided
  opt-in from the starter and is preserved by repair, sync and upgrade. Exact machine paths stay
  in the ignored user or local layer. No schema migration or automatic scaffold is added.
- Upgrade through the supported lifecycle to v0.1.35, then verify the installed version, routes
  and authored preservation. If a newer CLI reports a pristine older installation as partial,
  start the upgrade with the verified published CLI matching the installed version.
- The recipe is qualified for a Codex desktop coordinator, an ordinary relay and CLI-owned Claude
  sessions on macOS with Claude Code CLI 2.1.286. Not qualified: Windows live Claude or desktop
  wakeup, cross-host delivery, Claude-led reverse execution, and `.cmd` or `.bat` wrappers.
  macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience remain unchanged. Release and actual adoption are separate facts.

## v0.1.34 Release Notes

Agents working in Claude Code get an optional companion to the generic task coordination
contract. It maps sessions and names, task-chip commissioning, report-back between sessions,
worktrees and branches, permission modes, shared project memory, goals and schedules, pull request
status, archival, session citations and root-instruction loading to Claude Code surfaces. Official
references carry their check date; observed app contracts are labelled for recheck. The generic
contract and the Codex companion keep their meaning.

### Impact And Adoption

- `instruction-only change`: one new managed reference,
  `.codeheart/kit/docs/agent-interface/reference/claude-code-task-operations.md`, routed from the
  agent-interface README and from the closing pointer of `agent-task-coordination.md`, which now
  names both optional tool companions. No other managed document changes.
- `AGENTS.md` remains the only Kit-managed root contract; no `CLAUDE.md` is installed. The note
  explains when Claude Code reads `AGENTS.md`, the `@AGENTS.md` import for repositories that need
  a `CLAUDE.md`, and the user- or organization-level setting a personal `CLAUDE.local.md` needs.
- Upgrade through the supported lifecycle to v0.1.34, then verify the installed version, the new
  route and authored preservation. If a newer CLI reports a pristine older installation as
  partial because this release adds a managed path, start the supported upgrade with the verified
  published CLI matching the installed version; never hand-edit a lock. Config, module state,
  plans, local-user files and instructions outside the managed block remain consumer-owned.
- No runtime, schema, CLI, catalog migration, consumer CI or provider change is included;
  onboarding text is unchanged. macOS universal and Windows x64 and the unsigned, unnotarized
  internal/prototype HTTPS-plus-SHA256 audience remain unchanged. Release and actual adoption are
  separate facts.

## v0.1.33 Release Notes

Git recovery, shared visibility and usable integration now happen during ongoing work. Agents
commit coherent progress before epic acceptance, publish useful checkpoints under existing
authority, inspect relevant target changes at meaningful starts/resumes, and integrate accepted
independent outcomes without waiting for unrelated plan work. Concrete exceptions stay in existing
records with an owner and resolving event; no timer, Git wrapper or extra approval layer is added.

### Impact And Adoption

- `instruction-only change`: existing planning, execution, review and coordination routes use one
  canonical Git policy. Shared draft publication and main placement remain separate from approval
  of recommendations and execution. Push authority includes unpublished ancestry, not just a diff.
- Repository rollout now names default/integration branches and active worktrees. Prepare Kit-only
  adoption from each current target baseline, use supported upgrade preview/apply, verify authored
  preservation and required target gates, merge and verify remote-main adoption, then reconcile
  active worktrees. Held product ancestry may retain a documented local-only adoption commit.
- A healthy local pilot or published adoption branch is not completed main-branch rollout. Target
  CI remains owner-controlled; relevant evidence is retained without bypassing required checks.
- Upgrade through the supported lifecycle to v0.1.33. Config, module state, plans, local-user files
  and instructions outside the managed block remain consumer-owned. No runtime, schema, catalog
  migration, consumer CI rewrite or provider operation is included.
- macOS universal and Windows x64 and the unsigned, unnotarized internal/prototype
  HTTPS-plus-SHA256 audience remain unchanged. Release and actual adoption are separate facts.

## v0.1.32 Release Notes

Discovery, planning and execution now share coherent feedback and Git checkpoint defaults.
Intention elicitation and substantive technical planning remain; ordinary refinements, local
commits and review corrections no longer create needless approval or fresh-review loops.

### Impact And Adoption

- `instruction-only change`: coherent batches, proportionate inquiry, conditional script promotion,
  same-reviewer correction follow-up, applicable evidence reuse and scoped interruption recovery.
  Local commits save completed work; authorized publication and accepted PR merge remain separate
  from plan lifecycle. A merged draft does not authorize implementation.
- `validator-only change`: ordinary PR/main feedback is small; explicit candidate validation keeps
  native, upgrade, compatibility and integrity coverage. Explicit released-tag smoke follows
  publication without replaying source suites. Duplicate Go/build invocations are removed from CI.
  Markdown validation excludes generated `.codeheart/local/` tooling while checking owned docs.
- Upgrade through the supported Kit lifecycle, then verify installed version and active planning,
  execution, routing and tooling guidance at the intended worktree. Preserve authored plans,
  configuration and repository instructions. No catalog or product-plan migration is performed.
- macOS universal and Windows x64 support, catalog-to-binary integrity and the established unsigned,
  unnotarized HTTPS-plus-SHA-256 internal/prototype boundary remain unchanged. This release does
  not expand distribution commitments, authentication policy or provider authority.

Release availability, verified consumer adoption and future measured efficiency remain separate
facts. Product implementation and later plan amendments need their own authority.

## v0.1.31 Release Notes

Known bounded changes gain an installed routine route with existing-record evidence. Whole-plan
assignments name ordered epics, coherent Git checkpoints, delegated review, explicit direct
report-back and the intended final delivery boundary. Generic coordination remains usable without
Codex; an optional Codex note covers supported task/goal operations and archival consequences.

### Impact And Compatibility

- `instruction-only change`: routine eligibility, readable Plan/epic communication, meaningful plan
  titles, report-back, handover and distinct technical delivery/pilot status.
- `security or safety policy change`: whole-plan execution requests cover their specified
  implementation, validation, commits, normal pushes and PR updates. Existing sufficient authority
  is reused. Draft review and activation-only bookkeeping remain narrower. Merge, release,
  adoption, provider effects, exact-effect bindings, signing/audience limits and enforced tool
  gates still require their applicable authority and predicates; no permission code changes.
- `validator-only change`: ambiguous multiword legacy relation prose is classified as malformed
  rather than truncated into invented duplicate targets. Canonical frozen-history compatibility
  retains that evidence as warnings. Legacy/mixed modes stay strict; genuine duplicate targets,
  ambiguous identities/paths and all other guards remain blocking. Schema-v1 projection is unchanged.
- New managed routes and their root pointers are delivered through normal Kit upgrade. Consumer
  records, frozen registers, catalog configuration and discovery modes are not migrated or rewritten.
  Adoption must verify route discovery and preservation using the existing lifecycle route.

Release candidate, release availability, consumer adoption and real-use pilot evidence are tracked
separately. This source change alone does not claim a published release or consumer adoption.

## v0.1.30 Release Notes

`v0.1.30` is a focused canonical-migration compatibility correction for frozen legacy plan
registers. A complete reviewed canonical migration may now retain unsupported historical status
labels and malformed or unsupported historical relation forms as non-authoritative warnings,
without rewriting the register or weakening current catalog authority.

### Included

- Prospective and configured canonical views project only `legacy_status_unsupported`,
  `legacy_relation_malformed`, and `legacy_relation_unsupported` errors from the exact frozen
  `docs/repo/plans/plan-register.md` path as warnings.
- Legacy and mixed modes keep the same three problem codes as errors because the historical
  register still participates in their authority model.
- Duplicate IDs, canonical paths, fields, or relations; malformed dates or canonical paths;
  missing/ambiguous reconciliation; unsafe or unreadable sources; and every other register problem
  remain blocking in canonical mode.
- Migration still requires complete discovery-v2 inventory, exact ownership and branch review, a
  coherent reviewed ledger, clean checkpoint chronology, immutable source/config/candidate/policy
  bindings, and all existing transaction and activation guards.
- Sanitized regressions prove target-canonical migration readiness, configured canonical warning
  retention, strict legacy/mixed behavior, wrong-path rejection, authority-critical error
  preservation, input immutability, and zero frozen-register writes.

### Compatibility And Adoption

- This is a `validator-only change` with an `instruction-only change` to managed plan-catalog
  guidance. Consumers may use the normal v0.1.30 Kit upgrade path; the upgrade itself does not
  inventory, migrate, activate, normalize, repair, or sync a catalog.
- Consumer plan, register, ledger, catalog metadata, and config bytes remain unchanged by the Kit
  upgrade. Any later plan metadata migration and discovery-v2 activation remain separately guarded
  explicit operations.
- Existing config-v1/v2, discovery-v1/v2, migration-ledger-v1/v2/v3, catalog-v1/v2/v3, branch,
  remote-overlay, transaction, index, worktree, and activation bindings remain in force.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  and unnotarized under the established HTTPS-plus-SHA-256 internal/prototype boundary.

## v0.1.29 Release Notes

`v0.1.29` is a focused activation-ancestry correction for persisted discovery-v2 plan catalogs.
A reviewed activation checkpoint now remains valid after a normal merge or a later descendant,
including when the activation is incorporated through a non-first merge parent.

### Included

- Activation resolution searches the complete ancestry path from the exact ledger checkpoint to
  the validated target. It accepts only direct first-parent children of the ledger checkpoint whose
  plan-action digest matches the persisted binding.
- When a later merge wrapper also has the ledger checkpoint as its first parent and reproduces the
  activation result, the unique ancestry-minimal matching checkpoint remains authoritative.
  Independent matching siblings remain ambiguous and block.
- The ledger checkpoint must still be the exact ledger-only child of the reviewed evidence
  revision, and the selected activation must still be its exact direct child. Tree equality alone
  never proves incorporation.
- The guarded activation config is reconstructed from the config bytes at the ledger checkpoint,
  the ledger's reviewed precondition, and the persisted action binding, then compared byte for
  byte. A sibling with copied plan actions but changed config cannot gain activation authority.
- Sanitized regressions cover the exact activation, ordinary second-parent merges, safe
  descendants, unreachable or unrelated siblings, tree-only reparenting, wrong ledger bindings,
  wrong action digests or plan blobs, config forgery, and independent ambiguity across local,
  command-side, and portfolio validation routes.

### Compatibility And Adoption

- This is a `validator-only change`. Consumers may use the normal v0.1.29 Kit upgrade path; no
  catalog inventory, migration, reactivation, register normalization, sync, or repair is required.
- Existing config-v1/v2, discovery-v1/v2, migration-ledger-v1/v2/v3, catalog-v1/v2/v3, ownership,
  remote-overlay, transaction, index, worktree, and deferred-owner guards remain in force.
- Consumer plan, register, ledger, catalog, and config bytes remain unchanged by the upgrade. A
  repository whose reviewed activation was incorporated by a normal merge can validate that
  existing state directly after installing v0.1.29.
- Missing, rewritten, stale, unincorporated, reparented, digest-mismatched, or ambiguous evidence
  continues to fail closed with structured validation errors.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  and unnotarized under the established HTTPS-plus-SHA-256 internal/prototype boundary.

## v0.1.28 Release Notes

`v0.1.28` is a focused compatibility hotfix for `plans inventory`. Schema-v3 inventory now
validates legitimate frozen legacy-register evidence while malformed or ambiguous historical
evidence remains fail-closed.

### Included

- Raw legacy-register observations and strict schema-v3 wire projection use distinct internal
  representations. Repeated historical fields remain visible to validation instead of being
  silently selected or collapsed.
- Canonical `lifecycle` remains closed to canonical lifecycle values. The recognized
  pre-canonical `implementation-handoff-ready` status is preserved separately as closed typed
  `legacy_status` evidence; no lifecycle mapping is invented.
- `Last updated` is projected only as a second-precision UTC timestamp and `Completed` as a
  separate calendar date. Combined, duplicated, malformed, or unsupported values produce stable
  structured blockers and do not leak invalid strings into schema-v3 output.
- Canonical-document and relation evidence is all-or-nothing when malformed or ambiguous.
  Unsupported relation kinds, missing targets, duplicate relations, repeated canonical fields or
  values, unsafe paths, rooted paths, and platform-specific backslash paths project no ambiguous
  reconciliation authority.
- Sanitized fixtures prove deterministic bytes and digests, local/prospective canonical-target/
  remote-aware parity, schema validation, v1 compatibility, and zero writes to the frozen register
  or another consumer-owned file.

### Compatibility And Adoption

- This is a `validator-only change`. Consumers may use the normal v0.1.28 upgrade path; no catalog
  activation, plan migration, register normalization, sync, or repair is required.
- Inventory schema-v1 retains the exact v0.1.27 historical wire behavior, including recognized
  pre-canonical status and combined update/completion text. Schema-v2 discovery and schema-v3
  inventory behavior remain compatible with the v0.1.27 ownership, checkpoint, activation,
  transaction, and remote-overlay contracts.
- Frozen registers remain byte-for-byte unchanged. A consumer does not need to edit accepted
  legacy evidence for the hotfix; unsupported, malformed, duplicated, or ambiguous evidence must
  still be resolved through the existing reviewed workflow.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  and unnotarized under the established HTTPS-plus-SHA-256 internal/prototype boundary.

## v0.1.27 Release Notes

`v0.1.27` adds evidence-backed branch-ownership reconciliation so repositories can retain valuable
historical refs while migrating plan catalogs, and can safely defer one genuine active owner in
mixed mode without weakening fail-closed migration authority.

### Included

- Schema-v3 migration ledgers record candidate-scoped reviews for exact same-content non-owners,
  incorporated-history non-owners, active owners, deferred active owners, and blocking evidence.
  Proofs bind the evidence revision, policy and candidate set, logical ref, immutable tip, unique
  merge base, complete path transitions, Git modes, object IDs, content hashes, and relevant
  attributes.
- Incorporated-history clearance requires one complete stable-patch-equivalent transition already
  reachable from the reviewed target. Pull-request merge evidence may corroborate that proof but
  never replaces offline Git evidence.
- `plans catalog-activate` separates the reviewed evidence (`E`), ledger-only checkpoint (`L`), and
  guarded activation checkpoint (`A`). The schema-v2 mixed config binds the ledger bytes, branch
  evidence, activation base, migration action digest, and evidence scope without a self-referential
  digest.
- A genuine active owner may remain legacy only in mixed mode with exact frozen-cutover authority,
  one reviewed owner-tip candidate, and a mandatory pending incremental-migration follow-up.
  Direct canonical mode remains zero-gap and rejects deferral.
- Remote-aware inventories bind a public-safe normalized source identity, keep unmatched or
  ambiguous tracking evidence separate, and coalesce tracking/mirror observations only when their
  candidate proofs agree. Catalog v3 keeps mixed-grandfathered compatibility observations visible
  and reports `canonical_ready=false` until follow-up completes.
- Migration and activation recheck every authority binding before and after writes. Ref movement,
  target or candidate drift, dirty owner bytes, stale overlays, tampering, and post-write races
  fail with structured blockers and roll back atomically.

### Compatibility And Adoption

- Existing config-v1, ledger-v1/v2, and catalog-v1/v2 contracts retain their historical behavior.
  Operating Kit v0.1.25 and v0.1.26 reject config v2 and ledger/catalog v3 before writing; v0.1.27
  continues to accept supported historical inputs.
- Upgrade alone does not activate discovery v2, change catalog mode, write a clearance ledger,
  migrate plans, delete branches, or publish a portfolio cache. Existing config, plans, ledgers,
  registers, and consumer-owned files remain byte-preserved by the producer upgrade gates.
- Adoption is a separate reviewed workflow: create a prospective local or remote-aware inventory,
  review every branch candidate, commit the ledger alone directly after `E`, dry-run and apply the
  migration, activate through the guarded command, and validate mixed coverage and canonical
  readiness. When a deferred owner lands, reinventory and run the reviewed incremental migration.
- The proof engine requires Git 2.43 or newer. Missing or older Git routes to managed tooling
  readiness; proof safety is never downgraded.

### Consumer Impact And Release Boundary

- `instruction-only change`: managed migration, register, lifecycle, portfolio, refresh, and
  routing guidance documents evidence review, activation, incremental follow-up, and rollback.
- `validator-only change`, `consumer migration required`, and `security or safety policy change`:
  strict schemas, local/remote evidence recomputation, source-stable overlays, checkpoint binding,
  and transaction rollback protect the optional semantic adoption route.
- No branch deletion is required or recommended. Consumer installations and catalog migrations
  remain separate isolated follow-up tasks after this producer release is verified.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  and unnotarized under the established HTTPS-plus-SHA-256 internal/prototype boundary; publisher
  identity attestation does not extend beyond GitHub transport, repository control, and the
  published digest chain.

## v0.1.26 Release Notes

`v0.1.26` repairs the legacy lifecycle handoff so a valid schema-v1 installation can reach a
newer release through the documented upgrade command without manual lock editing.

### Included

- `upgrade --dry-run` accepts a compatible lock-v1 installation only after strict config and lock
  validation, exact profile/component checks, and byte-for-byte verification of every
  lock-declared managed file. It previews the lock 1-to-2 migration, target version, verified
  release evidence, and complete reconciliation plan without changing repository or binary bytes.
- `upgrade --yes` binds the handoff to the exact previous lock schema and SHA-256. The staged target
  binary rechecks that authority and strict forward direction before using the normal staged,
  lock-last lifecycle transaction to migrate the lock and reconcile content.
- Successful migration records lock schema 2, the target Kit version, verified catalog/archive/
  pack/content/binary provenance, generation 1 with previous generation 0, and the real upgrade
  transaction ID. Existing config, repository guidance outside the managed block, plans, memory,
  local-user state, and create-once surfaces remain unchanged.
- Failed target reconciliation restores the previous binary and rolls repository changes back.
  Incomplete rollback remains recovery-required evidence rather than a reported success.
- Current lock-v2 forward upgrades keep their existing behavior, including the released v0.1.25
  handoff wire on macOS and Windows. `repair` and `sync` still cannot authorize or perform a
  version change.

### Guarded Compatibility

- The migration path applies only to a schema-valid compatible lock v1 with a valid schema-v1
  consumer config, the supported profile/component identity, pristine regular lock-declared
  managed files, an unambiguous generated-surface declaration, and exactly one managed AGENTS
  section.
- Malformed or future locks, invalid config, unsafe or duplicate declarations, missing/modified/
  symlinked managed files, target-added managed-path overlaps, equal or backward targets, changed
  handoff authority, active transactions, and recovery-required state fail closed before mutation.
- No schema is relabeled in place and no preprocessing command is introduced. Manual lock editing
  is neither required nor supported.

### Consumer Impact And Release Boundary

- `instruction-only change`: managed lifecycle and bootstrap guidance documents the guarded
  lock-v1 preview, approval, transactional migration, and recovery route.
- `consumer migration required`: legacy consumers explicitly preview and approve the normal
  forward upgrade; the transaction performs the schema migration atomically.
- `validator-only change` and `security or safety policy change`: both public and hidden reconcile
  paths verify historical file authority, exact source-lock identity, forward version direction,
  and the complete release chain.
- Generic v0.1.19-style fixtures and direct command tests cover mutation-free preview, successful
  apply, preservation, provenance/generation evidence, rejection, target preconditions, rollback,
  current lock-v2 compatibility, and repair/sync non-bypass.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  and unnotarized under the established HTTPS-plus-SHA-256 internal/prototype boundary; publisher
  identity attestation does not extend beyond GitHub transport, repository control, and the
  published digest chain.

## v0.1.25 Release Notes

`v0.1.25` adds opt-in repository-wide plan-catalog discovery across Git-tracked,
repository-owned Markdown documentation trees at arbitrary depth.

### Included

- Discovery v2 recognizes any normalized tracked Markdown path containing an exact lowercase
  `docs` directory segment, including root documentation, nested product/package/domain trees, and
  repeated deeper documentation segments without fixed-depth glob behavior.
- Supported filename or genuine plan metadata discovers a candidate. Canonical discovery and
  implementation records require both a supported filename and valid metadata; metadata owns
  stable identity, filename/family qualification owns human-readable kind, and the document header
  owns lifecycle.
- One Git index/commit-tree classifier now drives list, validate, inventory, migration,
  changed-path ownership, remote baselines, branch overlays, and portfolio completeness.
- Catalog authority is limited to tracked regular blobs. Managed/local/user state, symlinks,
  gitlinks/submodules, nested repositories, external paths, ignored/untracked authority, and unsafe
  objects remain hard-unowned. Conventional fixture/vendor/generated/dependency/build-like plan
  signals stay visible blockers until moved or explicitly recorded in `excluded_roots`.
- Exact `README.md` plus genuine valid family metadata is required for new family authority;
  directory shape alone cannot promote a domain router.
- Structured plan views, inventories, migration ledgers, and portfolio completeness carry
  discovery-v2 provenance while plan metadata remains schema v1. An opt-in untracked authoring
  preview stays outside authoritative hashes, migration, remote evidence, and completeness.

### Compatibility And Adoption

- Existing repositories remain on discovery v1 after upgrade when the discovery version is absent
  or `1`. Upgrade does not expand their active candidate set, write metadata, change catalog mode,
  rewrite a register, create a cutover revision, activate v2, or promote a cache.
- Fresh repositories default to discovery v2. Existing repositories adopt it only after
  prospective inventory, ownership/exclusion review, semantic migration, complete local and
  required remote validation, and a separate reviewed config activation.
- When every formal candidate receives a supported filename and valid metadata, the normal route
  goes directly from legacy v1 to canonical v2. Mixed mode remains available for deliberately
  deferred filename-only records with exact original cutover/register proof, but it is not a
  mandatory middle phase and does not require a second cutover revision.
- Default-branch policy controls remote discovery. A v2-complete portfolio result requires
  compatible canonical evidence from every required member; v1, inaccessible, or incomplete
  members preserve the last complete cache rather than publishing false completeness.

### Consumer Impact

- `instruction-only change`: managed planning, migration, register, review, routing, and portfolio
  guidance documents discovery-v2 operation and recovery.
- `validator-only change`: local and remote plan commands share versioned candidate, ownership,
  provenance, and completeness validation.
- `consumer migration required`: semantic adoption is a reviewed repository-owned workflow after
  upgrade; it is never automatic.
- `security or safety policy change`: authority comes only from exact Git blobs, hostile Markdown
  remains inert, branch content cannot broaden default policy, and exclusions remain evidence.
- No component, scaffold, managed target, or consumer-owned path moves. Explicit activation, not
  installation, is the compatibility boundary.

### Validation And Release Boundary

- Persistent multi-root fixtures cover filename, metadata, mode, identity, family, ownership,
  migration, remote, cache, and cross-platform edge cases. A 100,000-path/10,000-Markdown
  benchmark proves deterministic output, bounded memory, and constant Git-process behavior.
- Full Go/Python, schema, Markdown, public-core, content-identity, routing, packaging, migration,
  release-contract, reproducibility, and catalog-to-binary gates precede publication. Ubuntu
  semantic, macOS universal, and real Windows x64 validation must agree on the release commit.
- Assets remain unsigned and unnotarized under the established HTTPS-plus-SHA-256
  internal/prototype boundary. The residual risk remains the lack of publisher identity attestation
  beyond GitHub transport, repository control, and the published digest chain.
- This release enables discovery-v2 adoption but does not activate it in existing repositories or
  perform Codeheart-HQ's separate plan metadata migration and canonical cutover.

## v0.1.24 Release Notes

`v0.1.24` adds repository-owned semantic plan metadata, generated local views, guarded legacy
migration, and on-demand branch-aware portfolio coordination.

### Included

- Discovery, implementation, and qualifying family records can carry stable repository-qualified
  semantic IDs, public-safe purpose and classification metadata, relations, and legacy aliases.
- `plans validate`, `plans list`, `plans inventory`, and `plans migrate` provide local validation,
  generated views, Git-backed evidence, semantic review, optimistic hashes, dry-run, transactional
  application, branch-owner skips, and idempotent reconciliation.
- `portfolio configure` and `portfolio scan` support explicit member or coordination-home identity,
  config-driven membership, local Git and authenticated GitHub discovery, default-branch baselines,
  changed-plan overlays from pushed unmerged branches, complete-cache semantics, and a separate
  repository-owned strategic overlay.
- Managed discovery, implementation, execution, review, setup, refresh, migration, and routing
  guidance lets a low-context agent operate the capability from a fresh Kit installation.
- A plan activation or user-requested material active-plan update authorizes only its canonical
  plan/log/direct-metadata branch checkpoint, intentional commit, and normal push. It does not
  authorize code, PR, merge, release, force-push, deletion, or destructive Git.

### Compatibility And Adoption

- Existing repositories continue in `legacy` mode when catalog configuration is absent. Existing
  registers and pending-sync evidence remain preserved; fresh repositories receive a stable
  register entry point and no new pending-sync file.
- Repositories adopting the catalog first upgrade to this release, inventory their current default
  and pushed active branches, review semantic decisions, enter `mixed` with an exact frozen legacy
  baseline, migrate unchanged plans, reconcile branch-owned plans, and enter `canonical` only after
  complete remote-overlay validation.
- Ordinary work continues during migration. Hash changes, dirty overlap, ambiguity, inaccessible
  overlays, and active ownership are explicit skips or blockers, never implicit overwrites.
- A coordination home discovers members from compatible Kit configuration and approved sources;
  no second committed repository registry or proactive service is introduced.

### Consumer Impact

- `instruction-only change`: managed references, runbooks, root routes, and templates describe
  semantic authoring, setup, refresh, migration, analysis freshness, and bounded activation push.
- `validator-only change`: new schemas and Go validation cover metadata, migration ledgers,
  catalogs, portfolio sources/overlays, config-v2 identity, relations, compatibility modes, and
  stable diagnostics.
- `backwards-compatible scaffold addition`: fresh repositories gain repo-owned portfolio README
  and strategic-overlay scaffolds. Missing files are created; existing README and repository-owned
  overlay bytes are preserved, except that the exact pristine overlay placeholder may be bound to
  the approved home ID.
- `consumer migration required`: semantic adoption requires a repository-owned reviewed migration;
  it is not forced by upgrade or sync. The existing register remains readable compatibility
  evidence.
- Placement/generated/local-path effect: committed plans and strategic interpretation stay under
  `docs/repo/`; rebuildable catalog, mirror, and machine-source state stays ignored under
  `.codeheart/local/`. This is additive and not a breaking placement-contract change.
- `security or safety policy change`: remote branch content is read as inert Git objects and never
  executed; scanner-owned Git disables hooks and inherited `GIT_*` influence; incomplete scans do
  not replace complete cache; credentials and machine-local source locators are excluded from
  commit-suitable remote-overlay evidence.

### Validation And Release Boundary

- Local Go/Python, schema, Markdown, public-core, manifest, packaging, routing, migration,
  containment, adversarial, and reproducibility gates precede publication.
- macOS universal and real Windows x64 remain the supported release platforms. Assets remain
  unsigned and unnotarized under the explicitly approved HTTPS-plus-SHA-256 internal/prototype
  boundary; the residual risk is the lack of publisher identity attestation beyond GitHub
  transport, repository control, and the published digest chain.
- This release makes portfolio rollout possible but does not upgrade a coordination home or member,
  migrate another repository, or modify a consumer plan or portfolio configuration.

## v0.1.23 Release Notes

`v0.1.23` makes Operating Kit version checks optional and user-directed. Agents no longer check
for a newer kit at session start, during onboarding, or merely because stored cadence metadata is
due.

### Included

- Root `AGENTS.md`, its managed template, lifecycle runbooks, routing references, and onboarding
  guidance now require an update lookup only when the user asks or an authorized task explicitly
  depends on the latest available release.
- First-run onboarding no longer promises quiet weekly checks or performs a version lookup as part
  of setup.
- `codeheart-operating-kit update-check` remains available as an explicit manual command. It stays
  silent when current in agent-notification mode and never applies an upgrade.
- Existing lockfile update metadata remains supported for compatibility and audit context, but its
  due date is informational and does not trigger work.
- The standard profile no longer declares a cadence. The profile schema continues to accept the
  former declaration as deprecated compatibility metadata so older declarations are not
  needlessly invalidated.

### Consumer Impact

- `instruction-only change`: managed guidance removes automatic, session-start, onboarding, and
  cadence-based version-check expectations.
- `validator-only change`: the active standard profile drops its cadence declaration while the
  schema retains backward-compatible acceptance of the legacy field.
- `security or safety policy change`: a read from an external release source now requires explicit
  user intent or a task-specific latest-version requirement.
- No migration or mandatory consumer action is required. Consumers adopt the policy through a
  normal Operating Kit upgrade or managed-content synchronization.

### Validation Boundary

- Source, schema, packaged-resource parity, Go/Python behavior, onboarding, release-contract,
  reproducibility, and isolated installer/upgrade checks are required before publication.
- macOS universal and Windows x64 remain the supported release platforms. Assets remain unsigned
  under the existing internal/prototype boundary; signing and notarization are not introduced by
  this release.
- Named consumer sync, local installed-kit mutation, command removal, and release-signing changes
  remain outside this release.

## v0.1.22 Release Notes

`v0.1.22` makes lifecycle operations transactional and release evidence non-circular. It adds
fail-closed state migration, repair, synchronization, and explicit upgrade behavior without adding
routine approval ceremony.

### Included

- A schema-validated desired-state graph and lock v2 classify absent, adoptable, current, drifted,
  stale-CLI, partial, invalid, legacy, active-transaction, recovery, and future-version states.
- `init`, `repair`, `sync`, `update-check`, `check`, and `onboard` use one transactional reconciler.
  Dry-runs do not mutate the target; failed operations clean up or retain recoverable evidence;
  rollback restores the prior installation.
- Compatible lock v1 installations migrate through `repair`. Consumer configuration, root
  instructions, plans, memory, local-user content, and modified retired managed files remain
  protected.
- Embedded `manifest.yaml` now identifies content only. Deterministic platform packs carry a pack
  manifest, and an external catalog carries archive locations and digests after packs exist.
- Catalog assets are bound to the requested version/platform filename, and pack extraction rejects
  traversal, symbolic links, special filesystem entries, excess entries, and declared or actual
  size-limit violations.
- `upgrade --dry-run` verifies a candidate without changing the installation. Only
  `upgrade --yes` may change the installed kit version, and the verified staged binary performs
  reconciliation and final health checks with restoration on failure.
- macOS universal and Windows x64 remain the supported release platforms. Release assets are
  published unsigned under the retained internal/prototype boundary; signing and notarization are
  not part of this release.
- One compact managed lifecycle runbook distinguishes command preconditions, approval, blockers,
  and recovery without adding a new workflow or evidence system.

### Consumer Impact

- `consumer migration required`: compatible lock v1 or drifted installations should run
  `repair`; version changes use the new explicit `upgrade --yes` path.
- `validator-only change`: component, profile, lock, content-manifest, release-catalog, and
  pack-manifest contracts are schema validated.
- `instruction-only change`: managed lifecycle and onboarding guidance route consumers to the
  correct command.
- `security or safety policy change`: path containment, transaction recovery, catalog-to-binary
  verification, and fail-closed upgrade rollback are enforced.
- No breaking placement-contract change is introduced.

### Validation Boundary

- Local source, schema, migration, transaction, rollback, reproducibility, installer, upgrade,
  routing, public-core, and Markdown validation plus real macOS and Windows workflow execution pass
  before tagging.
- Published installers and catalogs bind HTTPS release URLs to SHA-256 archive, pack-manifest,
  payload, content-manifest, and binary identities. The residual unsigned-boundary risk is the lack
  of publisher identity attestation beyond GitHub transport and repository control.
- Named consumer sync, local kit update, signing changes, Python removal, and new platform support
  remain outside this release.

## v0.1.21 Release Notes

`v0.1.21` adds generic script asset role doctrine for reusable script assets. It keeps the
existing L1-L4 recipe maturity model intact while distinguishing primitive scripts, workflow
scripts, helpers, local ad hoc scripts, and L3 thin command wrappers.

### Included

- Agent Interface now defines `primitive script`, `workflow script`, `helper`, and local ad hoc
  script boundaries inside the L2 reusable script asset model.
- Workflow scripts can compose deterministic phases, public script entrypoints, primitives, and
  helpers through documented contracts, while runbooks continue to own routing, approvals,
  ambiguity handling, fallback choices, and consequences.
- Helper guidance now keeps shared helpers at the narrowest durable owner boundary until real
  cross-boundary reuse exists, and clarifies that helpers may be import-only code.
- The standard explicitly rejects an L2 `command_wrapper` role; thin command wrappers remain L3
  and require repeated-use or distribution rationale.
- Planning, execution, and planning-review runbooks now add compact conditional checks for script
  role, workflow dependencies, helper placement, `scripts/README.md` role indexes, portability,
  and premature wrapper risk.
- Structure Governance now points promoted recipe asset placement questions back to the enhanced
  script-promotion standard instead of duplicating role rules.
- Python sync now recognizes the current `macos-universal` and `windows-x64` release pack
  platforms when refreshing old lockfiles, matching the Go CLI release metadata behavior.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed doctrine and planning
  guidance when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned scripts, runbooks, modules, local
  state, scaffolds, validators, and local configuration are not rewritten.
- Consumers adopt the new doctrine through normal sync or update.

### Validation

- Source validation covers Markdown timestamp validation, public-core validation, packaged
  resource parity, release manifest validation, Go tests, Python parity tests, installer tests,
  release asset tests, and staged release-pack validation before public tagging and publication.
- Release publication records the final release URL, live manifest checksums, and unsigned
  internal-prototype signing boundary.

## v0.1.20 Release Notes

`v0.1.20` introduces the self-contained Operating Kit bootstrap path. New macOS and Windows
installers install a compiled CLI release pack, so fresh consumers do not need Python, pip, Go, or
a package manager to complete base onboarding.

### Included

- The root CLI has a self-contained Go implementation for `onboard`, `inspect`, `init`, `sync`,
  `check`, and `update-check`, with Python-vs-Go behavior parity tests for the current command
  contract.
- macOS release candidates build
  `codeheart-operating-kit-<version>-macos-universal.zip` with a universal
  `bin/codeheart-operating-kit` binary.
- Windows release candidates build `codeheart-operating-kit-<version>-windows-x64.zip` with
  `bin/codeheart-operating-kit.exe`.
- macOS and Windows installers verify checksums, extract staged release packs, smoke-test the
  staged binary, and only then replace the runnable command.
- Legacy Python-wheel installs are migrated by installing the self-contained binary as the new
  runnable command while preserving existing legacy files for a later cleanup path.
- Base onboarding no longer offers, checks, installs, or repairs optional native capability tools.
  Optional tooling readiness remains task-specific and route-driven.

### Consumer Impact

- `consumer migration required`: consumers with an existing Python-wheel CLI install must run the
  installer repair or migration path to make the self-contained binary the runnable command.
- `validator-only change`: release manifest and release asset validation now accept
  `macos-universal` and `windows-x64` binary pack platforms.
- `instruction-only change`: bootstrap and release guidance describe self-contained platform
  packs and the no-Python base onboarding path.
- `security or safety policy change`: installers fail closed on checksum mismatch and staged
  binary validation failure, and the release runbook records the unsigned staged-asset boundary.

### Validation

- Source validation covers Go tests, Python parity tests, installer tests, release asset tests,
  release manifest validation, public-core validation, and Markdown timestamp validation before a
  public release run.
- GitHub Actions Validate run `28721777479` passed macOS and Windows source validation, including
  staged installers with Python and pip absent from the installer `PATH`.
- Public release publication records the final release URL, live manifest checksums, and
  signing/notarization boundary in the implementation execution log.

## v0.1.19 Release Notes

`v0.1.19` adds managed repo feedback capture for verified Codeheart GitHub organization members.
It gives agents a safe route for turning repo-specific runbook friction, script failures, docs
conflicts, and repeated detours into sanitized GitHub Issues without prompting non-technical or
unauthorized users.

### Included

- Agent Interface now includes `capture-repo-feedback.md`, an agent-facing runbook for detecting
  repo-owned feedback candidates, silently verifying existing `gh` auth and active Codeheart
  organization membership, checking GitHub Issues availability, drafting sanitized feedback, and
  asking before issue creation.
- Agent Interface now includes `enable-github-issues-feedback-intake.md`, a maintainer-facing
  setup runbook for approval-gated GitHub Issues enablement, label creation, issue-template
  guidance, and repo-feedback config recording.
- Agent Interface now includes `repo-feedback-item-format.md`, defining sanitized issue fields,
  title shape, recommended labels, forbidden content, and triage promotion routes.
- Root managed routes now expose repo feedback capture separately from Operating Kit feedback.
- The consumer config schema now accepts optional `repo_feedback` states for configured GitHub
  Issues destinations and disabled/suppressed feedback intake.
- Fresh installs still omit `repo_feedback`; absence means authorization-gated auto-check on
  first real feedback need.

### Consumer Impact

- `instruction-only change`: installed consumers receive repo feedback capture and setup guidance
  through normal sync or update.
- `validator-only change`: `.codeheart/kit.config.yaml` schema validation now understands
  optional `repo_feedback` config.
- `security or safety policy change`: agents must not prompt, install `gh`, use browser/manual
  fallback, create local drafts, or offer any feedback mechanism when `gh`, authentication, or
  active Codeheart organization membership cannot be positively verified.
- No forced migration is required. Existing consumer-owned files, local state, runbooks, modules,
  and repo-specific GitHub settings are not rewritten.

### Validation

- Release-readiness validation is recorded in the repo feedback capture execution log before
  public tagging and publication.

## v0.1.18 Release Notes

`v0.1.18` refines managed plan-register and portfolio coordination guidance so agents inspect the
target register before falling back to pending sync.

### Included

- Planning Workflows now requires agents to inspect the target coordination register and classify
  whether the intended plan-register change is compatible with current dirty state before choosing
  direct coordination-home updates or pending sync.
- Discovery, implementation planning, and implementation execution runbooks now point to the
  same compatibility test when a configured coordination home is present.
- The plan-register format reference now records that coordination-home sync requires a direct
  update, a pending-sync entry, or a recorded reason why neither applies.
- The `coordination-sync-pending` scaffold now uses clearer vocabulary for unavailable or unsafe
  coordination-home updates.
- Repository planning records include the completed plan-register dirty-target safety plan and an
  updated future repo-feedback-capture planning refinement.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed plan-register,
  coordination-home, and pending-sync guidance when they sync or update the Operating Kit.
- Existing consumer-owned `docs/repo/plans/coordination-sync-pending.md` files are not
  overwritten by sync. Consumers without that scaffold receive the clarified baseline when it is
  created.
- No forced migration is required. Existing consumer-owned plans, plan registers, pending-sync
  files, local state, validators, and CLI behavior are not rewritten.

### Validation

- Release-readiness validation is recorded in the plan-register dirty-target safety execution log
  before public tagging and publication.

## v0.1.17 Release Notes

`v0.1.17` adds the managed runbook-to-script promotion standard. The release keeps runbooks as
the policy, UX, routing, approval, and judgment layer while making reusable script assets the first
durable executable surface for fragile, repeated, or evidence-bearing mechanics.

### Included

- Agent Interface now includes `runbook-to-script-promotion-standard.md`, defining promotion
  triggers, non-promotion triggers, first-script scaffolding, helper/folder maturity, output
  contracts, tests, and review flags.
- Agent Interface now includes `promote-runbook-recipe-to-script.md`, an agent-facing workflow
  for promoting one deterministic runbook recipe into a tested reusable script asset without
  creating premature wrappers, CLIs, APIs, or broad automation surfaces.
- Operational Recipe Maturity now removes `Tested script block` as a durable maturity state and
  treats reusable script assets as the first durable executable form when justified.
- Planning workflows now require recipe-bearing plans and execution logs to name script
  placement, runbook caller, output contract, tests or fixtures, approval boundaries, and target
  scope when reusable script assets are involved.
- Structure Governance now points concrete script promotion, first-script scaffolding, and helper
  timing questions to the new promotion standard.
- The agent-interface component manifest now materializes the new managed reference and runbook
  during normal install or sync.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed guidance when they sync
  or update the Operating Kit.
- No forced migration is required. Existing consumer-owned runbooks, scripts, local state,
  scaffolds, modules, validators, and CLI behavior are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the runbook-to-script promotion standard execution
  log before public tagging and publication.

## v0.1.16 Release Notes

`v0.1.16` clarifies that managed `docs/business/` placement is for company or organization
business-operating records, not software architecture or application business-logic documentation.

### Included

- Structure Governance now describes `docs/business/` as company or organization
  business-operating records when a consumer repository intentionally stores them.
- Structure Governance now explicitly routes software product architecture, module design,
  platform solution design, application business logic, and implementation planning to the owning
  repository, product, module, package, or source-area docs.
- Packaged Structure Governance resources include the same wording.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed placement guidance when
  they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned business docs, product/module docs,
  planning docs, scaffolds, sync behavior, schemas, validators, and CLI behavior are not changed.

### Validation

- Release-readiness validation is recorded in the business docs placement clarity execution log
  before public tagging and publication.

## v0.1.15 Release Notes

`v0.1.15` hardens local runtime materialization and user-entered terminal prompt handling for
consumer repositories.

### Included

- Tooling readiness now defines consumer-mode runtime materialization: repo-local tooling is
  installed into ignored local runtime state such as `.codeheart/local/envs/python/`, not
  editable-linked from durable managed snapshots or mutable source checkouts.
- The baseline tooling catalog now carries the Python runtime lane rule: consumer-mode Python
  package installs are non-editable, while editable/source-linked installs are development-mode
  only in the owning source repository.
- Runbook authoring now defines visible-terminal handoff for terminal prompts that require user
  input, especially secrets, passwords, API keys, MFA codes, and keychain prompts.
- Tooling readiness and operation routing now tell agents to route owner/scope first, then handle
  local blockers through the shared readiness route, and to avoid hidden agent prompts for
  user-entered terminal values.
- Managed boundary and placement guidance now clarifies that generated install metadata belongs in
  ignored local runtime state, not committed or managed snapshots.
- Planning workflows, route guidance, packaged resources, and installed fallback inventory include
  the updated guidance.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed tooling-readiness,
  runbook-authoring, routing, and placement guidance when they sync or update the Operating Kit.
- `backwards-compatible scaffold addition`: prior `v0.1.14` consumers that missed the local
  runtime standard receive the existing `.codeheart/local/` ignore/config behavior through normal
  sync/update.
- No forced migration is required. Existing consumer-owned runbooks, module snapshots, plans,
  local user guidance, and runtime directories are not rewritten.
- No default local tool installation is performed. The baseline tooling catalog remains on-demand.
- Modules still own concrete package names, versions, entrypoints, smoke validation, service auth,
  and live provider preflight.

### Validation

- Release-readiness validation is recorded in the consumer runtime materialization hardening
  execution log before public tagging, release publication, and named consumer sync.

## v0.1.14 Release Notes

`v0.1.14` adds the managed Operation Routing And Dispatch Standard.

### Included

- Agent Interface now owns the full route-before-surface standard, including the dispatch
  sequence, authority hierarchy, ambiguity handling, capability advertisements, route registries,
  route cards, route-card fields, fresh low-context probes, and live-preflight boundaries.
- The managed root `AGENTS.md` block and installed fallback inventory now expose compact
  route-before-surface guidance and point to the full operation-routing reference.
- Structure Governance now explains where capability advertisements, route registries, route
  cards, canonical recipes, routing state, evidence, and local wrappers belong.
- Runbook authoring and planning workflow guidance now require routing-bearing work to apply the
  standard and prove it with fresh low-context routing probes when route-selection behavior
  changes.
- The source consumer-impact classification now clarifies that additive managed instruction,
  reference, runbook, template, or doc files under an existing component target can remain
  `instruction-only change` when they do not add a component, create or move consumer-owned
  scaffolds or generated paths, change validators, sync or ownership behavior, safety policy, or
  require consumer action.
- Packaged Agent Interface, Structure Governance, Planning Workflows, and root managed-block
  resources include the updated managed guidance.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed routing, placement,
  planning, and runbook-authoring guidance when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned route cards, runbooks, plans, state
  files, and local guidance are not rewritten.
- No provider-specific route cards or consumer-owned route registries are scaffolded by this
  release.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the operation routing and dispatch standard
  execution log before public tagging, release publication, and consumer proof.

## v0.1.13 Release Notes

`v0.1.13` adds a managed discovery-handoff gate for implementation planning.

### Included

- `draft-implementation-plan.md` now requires agents to check discovery handoff state before
  drafting normal implementation epics from a discovery document.
- Discovery-derived normal implementation plans now require implementation-handoff-ready
  discovery or recorded user approval, delegation, or revision of relevant
  `Implementation Capability Scope` blocks.
- `discovery-workflow.md` now points to the implementation-plan drafting runbook as the handoff
  enforcement point.
- `review-planning-document.md` now checks that discovery-derived plans do not bypass capability
  scope approval.
- Packaged planning-workflow resources include the updated managed runbooks.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed planning guidance when
  they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned plans, execution logs, runbooks, and
  local state files are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the discovery handoff gate execution log before
  public tagging, release publication, and named consumer sync.

## v0.1.12 Release Notes

`v0.1.12` adds managed tooling-readiness guidance for local environment blockers encountered
during module onboarding or operation.

### Included

- Agent-interface guidance now includes `handle-tooling-readiness.md`, one central hybrid runbook
  for missing local tools such as package managers, runtimes, CLIs, PowerShell modules, browser
  automation prerequisites, and document/PDF tooling.
- The managed root `AGENTS.md` block and installed fallback inventory now route agents to the
  tooling-readiness runbook before they install, repair, improvise setup, or declare a module
  capability unavailable.
- The runbook authoring standard now tells future runbooks to route generic local environment
  blockers through the managed readiness route while keeping module-specific install commands and
  live service preflight module-owned.
- Planning, execution, and planning-review runbooks now check tooling-readiness routing only when
  plans create or materially change runbooks that can encounter missing local tools.
- Structure-governance guidance now clarifies that it owns runbook placement while
  agent-interface owns durable runbook shape and generic tooling-readiness behavior.
- Packaged resources include the new readiness runbook and updated route files.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed guidance for local
  tooling blockers when they sync or update the Operating Kit.
- No default tool installation is performed. The baseline tooling catalog is on-demand, not an
  install bundle.
- No forced migration is required. Existing consumer-owned runbooks, module-owned runbooks, plans,
  execution logs, and local state files are not rewritten.
- Modules still own concrete module-specific commands, version requirements, authentication,
  permissions, and live external preflight.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the tooling environment readiness execution log
  before public tagging, release publication, and consumer proof.

## v0.1.11 Release Notes

`v0.1.11` adds managed doctrine and generic routing for committed, non-secret module and extension
state under `docs/repo/state/<module-or-extension-id>/`.

### Included

- Structure-governance guidance now defines `docs/repo/state/<module-or-extension-id>/` as the
  standard location for committed repo-owned module/extension routing state.
- The managed root `AGENTS.md` block now tells agents to discover installed modules through the
  module system present in the repository and check `docs/repo/state/<id>/` before asking repeated
  setup questions.
- The installed kit fallback inventory now routes agents to the module/extension state reference.
- Placement and managed-boundary guidance now clarify that local committed state routes work but
  does not replace live external preflight.
- Packaged resources include the new structure-governance reference and updated route files.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed placement and routing
  guidance for module/extension state when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned module files, runbooks, plans,
  execution logs, and local state files are not rewritten.
- No `docs/repo/state/` folder is scaffolded by this release. Modules or extensions create
  `docs/repo/state/<id>/` only when they have real committed non-secret state to store.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the module extension state routing execution log
  before public tagging, release publication, and consumer proof.

## v0.1.10 Release Notes

`v0.1.10` adds a managed runbook authoring standard and connects it to planning,
execution, review, and installed fallback routes.

### Included

- Agent-interface guidance now includes `runbook-authoring-standard.md` for human-facing,
  agent-facing, hybrid, and maintainer-facing durable runbooks.
- The standard defines compact intention blocks, user-visible flow requirements, agent execution
  path requirements, explicit approval and stop boundaries, and the narrow local language
  preference rule.
- Planning workflow runbooks now require runbook-authoring scope, audience class, intention-block
  coverage, execution checks, and review checks when plans create or materially change durable
  runbooks.
- Structure-governance guidance now routes durable runbook creation or material changes to the
  agent-interface standard.
- Packaged resources and fallback inventory include the new standard so installed consumers can
  discover it after normal sync or update.

### Consumer Impact

- `instruction-only change`: installed consumers receive stronger managed runbook authoring,
  planning, execution, and review guidance when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned runbooks, module-owned runbooks,
  plans, execution logs, and local state files are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the runbook authoring standards execution log before
  public tagging, release publication, and consumer sync proof.

## v0.1.9 Release Notes

`v0.1.9` refines managed plan-register doctrine for local repositories and configured
coordination homes. It keeps the existing `docs/repo/plans/plan-register.md` location and adds
clearer reference shapes for portfolio overview usage.

### Included

- Plan-register format guidance now clarifies that canonical planning documents may live outside
  `docs/repo/plans/` while the durable register still lives at
  `docs/repo/plans/plan-register.md`.
- Local and coordination-home entry examples now show repository-qualified IDs, canonical document
  pointer shapes, compact relation fields, and coordination notes.
- Coordinated portfolios may use repository-qualified local IDs so a member register and the
  coordination-home register can refer to the same plan with the same stable ID.
- Coordination-home guidance now reuses already repository-qualified member IDs and derives
  `<SOURCE-NAMESPACE>-<LOCAL-ID>` only for bare member-local IDs.
- Plan-register guidance now clarifies that registers own compact index metadata and relation
  pointers while canonical planning documents own detailed decisions, blockers, execution
  evidence, and rationale.
- Repository grouping guidance now allows coordination-home registers to group entries by owning
  repository when that improves scanning.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed plan-register doctrine
  when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned plan registers, pending-sync files,
  canonical plans, local runbooks, and local board-like surfaces are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the plan-register portfolio doctrine refinement
  execution log before public tagging or publishing.

## v0.1.8 Release Notes

`v0.1.8` clarifies coordination-home plan-register identity rules so multiple member repositories
can safely use local IDs such as `PR-001` while the coordination home keeps a unique portfolio
index.

### Included

- Plan-register format guidance now states that coordination-home entry IDs must be unique inside
  the coordination-home register.
- Member-repository entries promoted to a coordination home now use a stable source namespace plus
  the source local ID, such as `EXAMPLE-AUTOMATION-PR-001`.
- Coordination notes now preserve source local register IDs with
  `Source local register ID: <ID>`.
- Plan-register maintenance guidance now tells agents how to derive member namespaces from
  `portfolio.member_repository_id` and how to avoid copying bare member-local IDs into a
  coordination-home register.
- Coordination-home relation guidance now uses coordination-home IDs when represented entries are
  related inside the coordination-home register.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed plan-register doctrine
  when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned plan registers and pending-sync files
  are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release-readiness validation is recorded in the coordination-home register ID namespace
  execution log before public tagging or publishing.

## v0.1.7 Release Notes

`v0.1.7` improves managed planning workflow guidance so discovery handoff,
implementation planning, planning-document review, and implementation execution preserve intended
feature capability instead of accepting policy-only or under-covered plans.

### Included

- Discovery handoffs now require implementation capability-scope blocks for implementation-relevant
  decision groups included in normal handoff.
- Implementation planning now requires intended feature capability coverage from accepted
  discovery when available, or from user request and targeted research when no discovery exists.
- Checklist guidance now emphasizes capability-sized concrete tasks, non-negotiable details, and
  exact preflight/remediation paths for legitimate execution-time variability.
- Planning-document review now checks for quiet capability narrowing, support-structure-only plans,
  avoidable non-concreteness, and the lazy implementer failure mode.
- Implementation execution review now checks delivered feature capability against epic outcome and
  discovery capability scope when available.

### Consumer Impact

- `instruction-only change`: installed consumers receive stronger managed planning workflow
  guidance when they sync or update the Operating Kit.
- No forced migration is required. Existing consumer-owned plans, discovery docs, execution logs,
  and local runbooks are not rewritten.
- Consumers adopt the new guidance through normal sync or update.

### Validation

- Release validation is recorded in the implementation-planning quality execution log before
  public tagging or publishing.

## v0.1.6 Release Notes

`v0.1.6` hardens plan-register session references and lifecycle organization as an additive
planning-workflow doctrine release.

### Included

- Plan-register maintenance now includes a self-contained bounded session-reference resolution
  procedure for agents that cannot read their own session ID directly from runtime context.
- The session-reference procedure is metadata-first: it uses local Codex session filenames,
  modification times, and first-record session metadata before any filename-only phrase check.
- Session-reference fallbacks are explicit: `not recorded`, `ambiguous: <reason>`, and
  `not confidently identified`.
- Plan-register format guidance now shows session-reference examples for identified, missing,
  ambiguous, and not-confident states.
- Plan-register format guidance now recommends lifecycle grouping inside one default
  `docs/repo/plans/plan-register.md` for active/draft, completed, and superseded/archived
  entries.
- No separate archive register is created by default.

### Consumer Impact

- `instruction-only change`: installed consumers receive clearer managed plan-register doctrine
  when they sync or update the Operating Kit.
- No migration is required. Existing consumer-owned plan registers and pending-sync files are not
  rewritten.
- Consumers adopt the new guidance through normal sync or update.
- Plan-register session-reference guidance does not depend on agent-memory or session-ledger docs.

### Validation

- Release-readiness validation is recorded in the implementation execution log before public
  tagging or publishing.

## v0.1.5 Release Notes

`v0.1.5` prepares the Operating Kit plan-register model and optional portfolio coordination as an
additive, runbook-first release.

### Included

- Managed planning-workflow docs now define `docs/repo/plans/plan-register.md` as the formal
  planning register for plans, plan families, lifecycle state, relationships, and lightweight
  session references.
- Managed planning-workflow docs now define
  `docs/repo/plans/coordination-sync-pending.md` as the local queue for coordination-home updates
  that could not be applied because the coordination home was unavailable.
- New consumers receive plan-register and pending-sync baselines during init/onboarding.
- Existing consumers receive the same baselines through normal sync only when the files are absent.
- `sync` refreshes an existing marked Operating Kit block in `AGENTS.md` so configured portfolio
  coordination routes to the plan-register maintenance runbook.
- The optional `portfolio` config schema is presence-based: no block means no configured portfolio
  coordination. Supported roles are `member` and `coordination-home`.
- Agent-memory guidance now keeps `goal-register.md` available for informal, pre-plan, or
  transitional continuity while formal plans move to `docs/repo/plans/plan-register.md`.

### Consumer Impact

- `instruction-only change`: installed consumers receive managed plan-register doctrine,
  planning-workflow hooks, the agent-memory boundary clarification, and the lean `AGENTS.md` route
  when they sync or update the Operating Kit.
- `backwards-compatible scaffold addition`: `docs/repo/plans/plan-register.md` and
  `docs/repo/plans/coordination-sync-pending.md` are created only when absent and are then
  consumer-owned state files.
- `validator-only change`: `.codeheart/kit.config.yaml` validation accepts optional role-specific
  portfolio configuration and rejects incomplete or contradictory portfolio blocks.
- Existing consumer-owned content is preserved. Sync does not rewrite existing `goal-register.md`,
  `plan-register.md`, or `coordination-sync-pending.md` content.
- No forced migration is required, no automatic goal-register rewrite is performed, and no normal
  onboarding prompt asks users to configure portfolio coordination.
- Optional consumer action: after upgrading, run normal sync/check to receive absent planning
  state files and refreshed managed instructions.

### Validation

- Local validation covers Markdown timestamps, public-core hygiene, JSON schema structure, release
  manifest structure, init/onboarding/sync behavior, packaged fallback behavior, source/package
  resource parity, and the full Python test suite.
- Focused local tests passed under Python 3.12.11: `49 passed`.
- Full local tests passed under Python 3.12.11: `86 passed`.
- Local script validation passed for Markdown timestamps, public-core hygiene, JSON schemas, and
  release manifest structure.
- `git diff --check` passed.
- Local release asset build produced `codeheart-operating-kit-0.1.5-macos.tar.gz` and
  `codeheart-operating-kit-0.1.5-windows.zip`.
- Local macOS installer smoke installed `codeheart-operating-kit 0.1.5` from the generated asset.
- Local checksum mismatch validation failed closed as expected.

## v0.1.4 Release Notes

`v0.1.4` adds a public-safe feedback intake workflow for Operating Kit consumers and maintainers.

### Included

- Public GitHub issue forms now provide sanitized intake for rough feedback, bugs, doctrine gaps,
  install/sync/check issues, docs routing issues, and feature requests.
- Maintainer feedback triage docs and label taxonomy now define feedback lifecycle states,
  discovery and implementation handoff, consumer-specific closure, and accidental disclosure
  response.
- Managed agent-interface docs now route consumers to public-safe feedback submission guidance and
  a reusable feedback item format.
- `init` and `sync` now ensure `.codeheart/user/feedback/` is ignored as optional local draft
  space without scaffolding that directory.

### Consumer Impact

- `instruction-only change`: installed consumers receive managed feedback-submission guidance when
  they sync or update the Operating Kit.
- `security or safety policy change`: public feedback intake now requires sanitization, warns
  against sensitive public submissions, and defines maintainer no-copy disclosure response.
- Repository-governance addition: public GitHub issue forms and feedback lifecycle labels are now
  part of the maintainer intake workflow.
- CLI impact: `init` and `sync` add `.codeheart/user/feedback/` to `.gitignore` so optional local
  feedback drafts remain local-only by default.
- Optional consumer action: run `codeheart-operating-kit sync <path>` after upgrading to refresh
  feedback-intake instructions in an installed consumer folder or repository.
- Migration required: none for already installed consumers. Normal sync/update adoption is enough.

### Validation

- Local validation covers public-core hygiene, Markdown timestamps, JSON schema structure, release
  manifest structure, full CLI tests, and release asset naming for v0.1.4.
- Feedback-intake validation covers issue-form YAML structure, required public-core confirmation
  checkboxes, GitHub label existence, managed-doc packaging parity, packaged fallback install of
  feedback docs, init/sync gitignore behavior, release manifest metadata, and per-epic reviewer
  gates.
- Full local CLI tests passed under Python 3.14.3: `74 passed`.
- Manifest parity checks confirmed source and packaged component manifests and profile manifest are
  byte-identical, and release-manifest component checksums match source component manifests.
- Local release asset build produced `codeheart-operating-kit-0.1.4-macos.tar.gz` and
  `codeheart-operating-kit-0.1.4-windows.zip`.
- Local macOS installer smoke installed `codeheart-operating-kit 0.1.4` from the generated asset.
- Local checksum mismatch validation failed closed as expected.

### Deferred

- CLI-assisted feedback drafting is deferred until real public issue examples prove the intake
  fields and local metadata needs.
- `.codeheart/user/feedback/` scaffold creation remains deferred; the path is optional ignored
  draft space, not a synchronized backlog.
- Private security reporting remains deferred to a focused security intake plan.

## v0.1.3 Release Notes

`v0.1.3` replaces thin managed planning, memory, and structure-governance guidance with the
consolidated public-core doctrine extracted from the mature AWS Platform repository.

### Included

- Managed planning-workflow docs now include fuller implementation-plan drafting, implementation
  execution, planning-document review, and planning-lifecycle doctrine.
- Managed agent-memory docs now distinguish curated continuity state from session transcripts and
  define goal-register, session-ledger, untriaged-session, and entry-format maintenance rules.
- Managed structure-governance docs now define repository documentation structure, durable naming
  and placement decisions, managed-content boundaries, documentation placement changes, and index
  maintenance.
- Consumer `docs/repo/README.md` scaffolding routes generic documentation and structure questions
  to managed Operating Kit governance while leaving repository-specific docs local.

### Consumer Impact

- `instruction-only change`: installed consumers receive stronger managed operating instructions
  when they sync or update the Operating Kit.
- Optional consumer action: run `codeheart-operating-kit sync <path>` after upgrading to refresh
  managed planning, memory, and structure-governance instructions in an installed consumer folder
  or repository.
- Review local duplicates after syncing: local planning, memory, or documentation-governance docs
  should become wrappers, repository-specific extensions, or archived historical references when
  the managed kit now owns the generic rule.

### Validation

- Local validation covers public-core hygiene, Markdown timestamps, JSON schema structure, release
  manifest structure, full CLI tests, and release asset naming for v0.1.3.
- Full local CLI tests passed under Python 3.12: `72 passed`.
- Manifest parity checks confirmed source and packaged component manifests, profile manifest, and
  release manifest are byte-identical, and release-manifest component checksums match source
  component manifests.
- Local release asset build produced `codeheart-operating-kit-0.1.3-macos.tar.gz` and
  `codeheart-operating-kit-0.1.3-windows.zip`.
- Local macOS installer smoke installed `codeheart-operating-kit 0.1.3` from the generated asset.
- Local checksum mismatch validation failed closed as expected.

### Deferred

- Product-specific or Foundry-specific operating profiles. This release keeps the `standard`
  profile general and instruction-only.

## v0.1.2 Release Notes

`v0.1.2` replaces the managed discovery workflow with the consolidated public-core workflow and
refreshes sync metadata when installed consumers update managed kit files.

### Included

- Managed `discovery-workflow.md` now includes the consolidated intention-led, normal discovery,
  and goal-style discovery workflow in one public Operating Kit runbook.
- Deep Discovery is now an explicit autonomous discovery mode that users can trigger with `/goal`
  plus a discovery document path. The runbook defines success criteria, decision-inventory passes,
  helper-agent research and review, reviewer exchange summaries, and manual-review readiness.
- Implementation-handoff readiness is separated from manual-review readiness so deferred or
  unresolved implementation-shaping decisions cannot silently become a normal single-path handoff.
- `sync` refreshes installed lock metadata from the currently installed CLI resources, including
  `kit_version`, selected component metadata, release metadata defaults, and managed-file
  checksums.

### Consumer Impact

- `instruction-only change`: installed consumers receive the expanded managed discovery workflow
  when they sync or update the Operating Kit.
- CLI impact: `sync` updates stale lock metadata to match the installed CLI version and managed
  resource checksums.
- Optional consumer action: run `codeheart-operating-kit sync <path>` after upgrading to refresh
  managed discovery instructions in an installed consumer folder or repository.

### Validation

- Local validation covers the consolidated discovery workflow copy, public-core hygiene, Markdown
  timestamps, JSON schema structure, release manifest structure, sync metadata refresh from a stale
  lock, unsupported-platform release metadata preservation, packaged-resource release metadata
  refresh, and release asset naming for v0.1.2.
- Full local CLI tests passed: `72 passed`.
- Local release asset build produced `codeheart-operating-kit-0.1.2-macos.tar.gz` and
  `codeheart-operating-kit-0.1.2-windows.zip`.
- Local macOS installer smoke installed `codeheart-operating-kit 0.1.2` from the generated asset.
- Local checksum mismatch validation failed closed as expected.

### Deferred

- Splitting the discovery workflow into shorter companion references. This release intentionally
  keeps one managed runbook as the canonical workflow source.

## v0.1.1 Release Notes

`v0.1.1` is an onboarding-contract hardening release for Codeheart Operating Kit.

### Included

- Public `README.md` `Start Here` prompt that keeps the first user prompt short and points to the
  latest public `bootstrap.md`.
- Hardened public `bootstrap.md` agent contract for language-first setup, explicit project-name
  selection, explicit target-folder selection, setup-plan preview, and write confirmation.
- Managed onboarding reference and runbook updates that make purpose optional context instead of a
  required setup branch for the `standard` profile.
- Neutral onboarding examples only: `Yourname-Automation`, `Companyname-Automation`,
  `Productname-Development`, `Teamname-Operations`, and `Existing-Project-Name`.
- Non-interactive onboarding policy that reserves `--yes` for explicit automation or repair flows
  where the user-owned decisions are already supplied.

### Consumer Impact

- `instruction-only change`: public bootstrap, public README, managed onboarding reference, and
  managed onboarding runbook now tell agents not to infer setup decisions.
- `validator-only change`: public-core validation now rejects legacy real-looking onboarding
  examples in public onboarding surfaces.
- `security or safety policy change`: non-interactive onboarding write behavior now fails closed
  when `--yes` is used without explicit target folder and project name decisions.
- CLI impact: `onboard` no longer supplies default target, project name, or purpose values;
  `init` can create a standard setup without purpose metadata.
- Schema impact: `setup_purpose` remains valid when present, but is no longer required for new
  `standard` profile configs.
- Installer impact: macOS and Windows installer defaults point to `v0.1.1` release assets.
- Known consumer action: none for installed consumers; existing `setup_purpose` metadata remains
  supported.

### Validation

- Local validation covers onboarding prompt order, explicit decision requirements, no-write
  behavior without `--yes`, config compatibility with and without `setup_purpose`, public-core
  hygiene, release manifest consistency, release asset build, and local macOS install from built
  assets.

### Deferred

- Purpose-specific installed profiles.
- Foundry module selection during onboarding.
- End-to-end external agent simulation.

## v0.1.0 Release Notes

`v0.1.0` is the first public Codeheart Operating Kit release.

## Included

- Public bootstrap instructions in `bootstrap.md`.
- macOS user-level installer in `install.sh`.
- Windows user-level installer in `install.ps1`.
- macOS release asset `codeheart-operating-kit-0.1.0-macos.tar.gz`.
- Windows release asset `codeheart-operating-kit-0.1.0-windows.zip`.
- SHA-256 checksum files for both platform assets.
- Release manifest `manifest.yaml`.
- Managed Operating Kit docs packaged inside the CLI wheel and described by component manifests.
- `standard` profile for G1 repository and agent-memory scaffolding.
- `codeheart-operating-kit` commands: `onboard`, `inspect`, `init`, `sync`, `check`, and
  `update-check`.
- Native Codex capability status reporting for documents, spreadsheets, presentations, browser,
  and PDF support.

## Consumer Impact

- `component addition`: first public component set, profile, schemas, validators, and managed docs.
- `instruction-only change`: first public operating instructions, runbooks, and references.
- `validator-only change`: first public validation scripts and CI validation matrix.
- `backwards-compatible scaffold addition`: consumer repository docs and agent-memory scaffolds
  are created only when absent.
- `consumer migration required`: existing repositories adopting the kit must run onboarding or
  initialization to add `.codeheart/` metadata and the managed `AGENTS.md` block.
- `breaking placement-contract change`: G1 establishes `.codeheart/kit/` as the managed kit root
  and intentionally does not create a `docs/workspace/` surface.

## Validation

- GitHub Actions validates Linux CLI tests, public-core hygiene, Markdown timestamps, JSON schema
  structure, release-manifest content, native capability tests, release asset build, macOS
  installer smoke, and Windows installer smoke.
- Public release smoke validation is available through the manual `Validate` workflow with
  `release_version` set to `v0.1.0`.
- Installers verify SHA-256 checksums and fail closed on checksum mismatch.

## Deferred

- Signed release artifacts.
- Linux installer asset.
- Homebrew, winget, npm, GitHub Packages, and CodeArtifact publication.
- Specialized profiles beyond `standard`.
- Foundry module selection during onboarding.
