Last updated: 2026-12-23T23:10:21Z (UTC)

# Runbook Authoring Standard

Use this reference when creating or materially changing a durable runbook.

This standard improves how agents use runbooks and how humans experience runbook-guided work. It
does not require a mass retrofit of existing runbooks, and it does not turn every short maintainer
checklist into a large template. Apply the parts that match the runbook audience, blast radius,
repeatability, and ambiguity.

Use the four phases below to draft the runbook. Give the finished runbook headings that describe
the operator's work.

## 1. Define the outcome

### 1.1 Identify the audience

Name who will carry out the procedure and who decides questions outside that operator's authority.
Choose the [primary audience](#audience-classes) that fits that division of responsibility.

### 1.2 Define observable success

Describe the result the operator can verify. Put it in the [intention block](#compact-intention-block)
so the operator knows what counts as completion.

## 2. Before you start

When user input or approval is expected, put a short **Before you start** section near the top
of the finished runbook. It should let an operator with a complete assignment proceed directly.

### 2.1 Resolve required inputs

List the values needed for the first action and later steps, their accepted formats, and where
the operator can find them. Read the assignment and relevant records before asking the user.

### 2.2 Identify existing approvals

State which target, actions and limits the assignment covers, including verification and
documented recovery where authorized. Place any required later confirmation at the step where
the decision can be made. [Authority reuse](#authority-reuse)

### 2.3 Group open questions

Give the operator one concise opening request for independent decisions that still belong to the
user. Where one answer determines the next question, state that dependency. Skip the request
when the inputs and authority are already clear.

## 3. Write the procedure

### 3.1 Describe the normal sequence

Put actions in execution order and give the commands or other concrete instructions the operator
needs. Number phases and substeps where sequence, recovery or handoff relies on them.

### 3.2 Explain how to verify the result

For each consequential change, say where to look and what observation is enough to proceed.
Flag any required fresh check or separate reviewer up front. Connect the final check to the
success condition from phase 1.

### 3.3 Define when to recover, stop or ask

Identify the evidence that permits a documented retry or resumption. If the outcome stays
uncertain, say what to preserve and who owns the handoff. Identify who can authorize any proposed
change in scope. [Procedure numbering and recovery](#procedure-numbering-and-recovery)

## 4. Check the finished runbook

### 4.1 Walk through it as a fresh agent

Start with only the inputs, access and references the runbook promises. Find the first action
and apply the [fresh-operator test](#fresh-operator-test).

### 4.2 Check recovery and handoff

Walk through any interruption the runbook claims to handle. Can the next operator identify the
original action, its last confirmed state and the step to resume or the owner to contact?
Use the [review checklist](#review-checklist) for the runbook's audience.

## Proportionate Detail And Necessity

Start with the intended outcome and the concrete failure each obligation prevents. Keep real
identity, authority, preservation and integrity controls. Remove unjustified ceremony, duplicate
records and checks before optimizing them or replacing them with another mechanism.

Scale detail to ambiguity, actual support commitments, risk and cost of reversal. Preserve useful
technical context and explicit consequential boundaries while allowing ordinary implementation
judgment. Existing tools and records should suffice unless a demonstrated gap warrants more.
Use one meaningful review with focused same-reviewer corrections; a small wording fix does not
need another whole-runbook review. Validate affected behavior during iteration and broader
acceptance on a coherent candidate; retain evidence whose relevant inputs remain applicable.

## Audience Classes

Declare one primary audience near the top of every new or materially changed durable runbook.

`human-facing`

The runbook guides a conversation with a user. It must make the user's goal clear, ask for
decisions in a manageable order, provide help for values the user may not know, and keep internal
agent mechanics out of user-facing copy.

`agent-facing`

The runbook gives agents an execution path. It must name source of truth, inputs, preconditions,
tool or command lane, ordered procedure, approval gates, stop conditions, evidence, and
validation. A fresh agent should not need to invent the workflow.

`hybrid`

The runbook has both user-facing conversation and operator execution. It must separate user copy
from operator notes so internal mechanics do not leak into the user's experience.

`maintainer-facing`

The runbook guides maintainers through repository, release, governance, or operational work.
Short maintainer runbooks may stay short when ambiguity and blast radius are low. Higher-risk
maintainer runbooks need explicit authority, evidence, validation, and stop conditions.

## Compact Intention Block

Use this compact block near the top of every new or materially changed durable runbook:

```text
Audience: human-facing | agent-facing | hybrid | maintainer-facing

Intent:
<what this runbook is trying to achieve and what good behavior looks like>

Success:
<observable successful outcome>

Agent judgment boundary:
<what the agent may adapt, and what it must not invent or bypass>

Stop boundary:
<when to stop further changes, what to preserve, and who owns the next decision>
```

The intention block helps the agent handle edge cases. It does not replace concrete execution
steps for risky, ambiguous, or external-state-changing work.

For human-facing runbooks, describe how to guide the user through the decisions they own.
Resolve inputs from the assignment and available records first. Group independent open questions
up front. When one answer determines which question applies next, ask in sequence. A complete
assignment can proceed immediately.

For agent-facing runbooks, the intent should describe the desired execution behavior: use the
named lane, inspect before writes, record evidence, validate results, and stop before inventing
high-impact actions.

## Authority Reuse

State intended effects and required gates explicitly. Match existing authorization to the target,
scope, limits and action-time inputs before asking. A whole-plan execution grant can cover its
planned implementation, validation, coherent commits, normal pushes and PR work; final integration,
release and adoption must have a named owner and included, delegated or reserved boundary. Draft
review and activation-only publication remain narrower. Use `agent-task-coordination.md`.

A generic instruction to ask before an effect must not become a repeated question when the user's
request or valid earlier authorization already covers it. Specific exact-effect approvals, fresh
confirmations, signing/audience rules and binding tool controls remain applicable. Never invent an
approval reference or bypass a rejection. Prepare a concrete reviewable result before requesting
an uncovered decision, name the requirement and explain the missing authority. Leave
[delegated decisions](agent-task-coordination.md#delegated-decisions-and-escalation)
with their assigned owner.

For an agent-led procedure, name the actions the assignment covers, including verification and
documented recovery when authorized. Resolve any outstanding user decisions together before
execution where possible. If a proposed action exceeds the assignment, stop before taking it
and bring the decision to the owner authorized to expand the scope. Ask the user when that
decision or a required confirmation belongs to them.

## Procedure Numbering And Recovery

Number phase headings in multi-stage procedures when order, handoff or recovery depends on them.
Number substeps such as `3.1 Submit the request` and `3.2 Verify the outcome` when an operator
needs to refer back to a precise action. A short sequence can use one numbered list. Use plain
bullets for inputs, observations and checks that can be read in any order. Include a short linked
outline when an operator is likely to enter or resume a long runbook midway.

For a step that can leave a change partially applied or its outcome unknown, describe how the
operator should act on the available evidence.

- **Recover.** Explain how to find the original operation and check its actual state. Name the
  evidence that permits monitoring, resuming at a particular step or safely retrying. A lost
  reply alone is insufficient evidence for a retry.
- **Stop further changes.** If authorized read-only checks cannot resolve the outcome, preserve
  the affected state and hand the operation reference and last confirmed state to the named
  recovery owner. Record which success checks remain outstanding.
- **Ask for a decision.** Identify the proposed next action and who can authorize it. Ask the
  user only when that decision belongs to them.

## Human-Facing Runbooks

Human-facing runbooks must include a `User-Facing Flow` section or equivalent.

Required quality bar:

- State the user's plain-language goal and expected outcome before technical detail.
- Provide exact or near-exact wording for critical turns.
- Group the independent decisions the user can answer now in a concise opening request.
  Pace dependent or complex choices so each answer informs the next question.
- Present visible choices when the option set is small.
- Put the recommended default first when a safe default exists.
- Keep internal file paths, local state, logs, and implementation mechanics out of first-turn copy.
- Explain how the user can find values they may not know.
- Verify authority before writes, sign-ins, installs, external changes, destructive actions or
  sensitive reads. Reuse a sufficient existing request/approval; ask only for uncovered effects
  or a specific confirmation the actual owner contract still requires.
- Use visible-terminal handoff when the user must type or paste values into a terminal prompt.
- Route missing local tooling through `../runbooks/handle-tooling-readiness.md` and offer
  blocker-specific choices instead of broad "install tools" prompts.
- End with a clear result and next step.

### Language Preference

Before asking for setup language in a human-facing or hybrid flow, check whether an agent-visible
`.codeheart/user/preferences.yaml` file exists and contains a readable `language` value.

When a readable `language` value exists, continue the current flow in that language.

When the file supplies no readable preference, use the language already established for this
conversation. Ask once if the language is unresolved or the setup procedure requires an explicit
selection.

Do not expand this rule into a broad preference system inside a runbook. Broader preference
handling belongs in separate Operating Kit guidance.

## Agent-Facing Runbooks

Agent-facing runbooks must be executable by a fresh agent without inventing consequential workflow or authority.
Ordinary implementation details can remain adaptable.

Required quality bar:

- State the goal and non-goal.
- Name the source of truth and required read order.
- List required inputs and accepted formats.
- State preconditions and tool readiness checks.
- Name the execution lane, such as CLI, API, portal, document surface, or managed runbook.
- Route missing generic local prerequisites through `../runbooks/handle-tooling-readiness.md`
  before improvising install or repair guidance.
- Provide an ordered procedure with concrete commands, API calls, document edits, or portal steps
  where applicable.
- For external-state-changing, destructive, sensitive, release or security-relevant actions,
  identify the authorization that covers the step and any confirmation still required at execution.
- Use visible-terminal handoff before any step that requires user-entered terminal input.
- For a recoverable interruption, specify the evidence and authorized next step. For an unresolved
  outcome, name the stop condition and recovery owner.
- Define evidence and run-record requirements.
- Define validation that proves the requested outcome, not only that commands ran.
- Include rollback, retain, offboarding, or cleanup guidance when relevant.

### Fresh-operator test

Can a fresh operator complete a supported case and verify the outcome using the stated inputs,
within their authority, and knowing which decisions are theirs? Specify an exact command or
sequence when correctness, safety, or recovery depends on it. Where several techniques are valid,
state what the operator may choose and how to verify the result.

### Recipe-Bearing Runbooks

When a runbook section becomes a repeatable operational recipe with inputs, preconditions,
execution, evidence, and validation, apply the operational recipe maturity reference. Installed
path: `.codeheart/kit/docs/agent-interface/reference/operational-recipe-maturity.md`.

Use that reference to distinguish ordinary guidance, structured runbook recipes, reusable script
assets, command wrappers, and mature API or tool surfaces. Use
`runbook-to-script-promotion-standard.md` when deterministic mechanics are fragile, repeated,
evidence-bearing, or likely to become a reusable script asset. Do not copy either full model into
each runbook.

### Routing-Bearing Runbooks

When an agent-facing or hybrid runbook handles a repeated routing-bearing operation, expose its
routing contract before recipe execution begins.

A runbook is routing-bearing when it selects an owner, route, execution surface, target scope,
approval class, or external/service path for repeated work. In that case, either:

- point to the owning route card or route registry; or
- include a compact routing section that names the intent family, domain, scope, authority source,
  execution surface, preconditions, approval class, stop conditions, and evidence expectation.

Use `operation-routing-and-dispatch.md` for route-before-surface behavior, authority hierarchy,
capability advertisements, route registries, route-card fields, ambiguity handling, and fresh
low-context routing probes.

Keep route selection separate from recipe execution. The route or route card chooses the lane and
preconditions. The runbook recipe performs the work after routing is complete.

## Hybrid Runbooks

Hybrid runbooks must separate user copy from operator-only material. Use these sections unless a
local runbook shape gives the same separation more clearly:

```text
## User-Facing Flow
## Operator Notes
## Execution Path
## Stop Conditions
## Evidence And Validation
```

User-facing flow owns what the user sees. Operator notes own internal state, file paths, local
configuration, tool selection, and implementation cautions. Execution path owns the work. Stop
conditions and evidence must be visible enough for reviewers to confirm the runbook is safe.

## Visible-Terminal Handoff

Agent-run terminal tools are execution surfaces. A durable runbook must not assume the user can see
or interact with an agent tool terminal, even when that terminal can display an interactive prompt
to the agent.

Use visible-terminal handoff whenever the user must type or paste a value into a terminal prompt,
especially for secrets, passwords, API keys, MFA codes, or local keychain prompts. The runbook
should tell the agent to:

1. prepare the command and working directory;
2. use a user-visible terminal surface when one is safely available, or provide the exact command
   and working directory for the user to run in their own terminal;
3. tell the user exactly what remains to type or paste and when to press Enter;
4. wait for the user to report completion before continuing or validating.

Do not ask the user to paste sensitive values into chat. Do not ask the user to interact with a
hidden agent tool prompt. Normal noninteractive commands may still run through the agent's shell or
tooling surface when no user-entered terminal input is required.

## Maintainer-Facing Runbooks

Maintainer-facing runbooks may be concise when the procedure is low risk, familiar, and
unambiguous.

Add more structure when the runbook controls:

- public releases;
- repository governance;
- public-core safety;
- generated or managed content;
- consumer sync behavior;
- external services;
- destructive cleanup;
- security-sensitive changes.

Higher-risk maintainer runbooks should include:

- trigger and authority;
- required inputs;
- required references;
- ordered procedure;
- evidence record;
- validation;
- stop conditions;
- release, migration, rollback, or handoff notes when relevant.

## Tooling Readiness And DRY Architecture

When a durable runbook can encounter missing local tooling, keep the responsibilities separate:

- the runbook names required tools, capability unlocked, readiness checks, and module-owned
  service preflight;
- `../runbooks/handle-tooling-readiness.md` owns the generic missing-tool conversation, approval
  gate, blocker-specific user choices, local machine layer, default repo-local Python venv
  convention, consumer-mode runtime materialization rule, visible-terminal handoff pattern for
  local-tooling prompts, and return-to-runbook behavior;
- module-owned runbooks and references own concrete module-specific package names, version
  requirements, entrypoints, smoke validation commands, service caveats, and source-development
  setup when needed;
- structure governance owns where the runbook belongs, not the internal runbook shape.

Do not duplicate generic package-manager, runtime, or local-tool setup guidance across multiple
managed Operating Kit runbooks. Use a concise route to the tooling-readiness runbook unless the
implementation plan explicitly creates or changes the shared readiness route itself.

Consumer-mode module runbooks should declare package facts and validation commands without
teaching generic environment procedure. Editable or source-linked installs belong only in
development-mode guidance for the owning source repository.

Local environment blockers include missing package managers, shell runtimes, CLIs, PowerShell
runtime, PowerShell modules, PATH discovery, browser automation prerequisites, and document/PDF
tools. They also include repo-local Python package setup blocked by an externally managed Python.
Service blockers such as external sign-in, tenant consent, admin roles, mailbox access, SharePoint
permissions, licenses, app readiness, API authorization, or live external preflight remain
module-owned.

## Review Checklist

Use this checklist when reviewing a new or materially changed runbook.

Audience and intention:

- The runbook declares exactly one primary audience class.
- The compact intention block is present and understandable.
- The success condition is observable.
- The judgment boundary says what the agent may adapt.
- The stop boundary identifies when further changes stop and who owns recovery or a decision.

Human-facing checks:

- The user goal is clear before technical detail.
- Critical user turns have exact or near-exact wording.
- The first turn avoids internal mechanics.
- Independent open questions are grouped up front. Dependent questions follow the answers they need.
- Help text exists for hard-to-find values.
- Approval requirements are explicit before controlled effects, existing sufficient authority is
  recognized, and fresh questions are limited to uncovered decisions or specific mandatory gates.
- User-entered terminal prompts use visible-terminal handoff.
- Language preference is reused when a readable local `language` preference exists.
- Missing local tooling routes to the managed tooling-readiness runbook with concrete user
  choices.

Agent-facing checks:

- Source of truth and inputs are clear.
- Preconditions and tool readiness checks are clear.
- The execution lane is named.
- Routing-bearing runbooks expose their routing contract or point to the owning route card or
  route registry.
- Route selection is separate from recipe execution.
- Missing generic local tools route to the managed tooling-readiness runbook.
- A fresh agent can follow the ordered procedure and locate the precise step cited for handoff
  or recovery.
- Recipe-bearing sections follow the operational recipe maturity reference.
- Fragile, repeated, or evidence-bearing mechanics follow the runbook-to-script promotion
  standard.
- Long inline implementations are replaced by reusable script asset invocations when a script
  exists.
- The agent can identify which steps existing approval covers, what evidence permits recovery,
  when to stop further changes and which decisions require the user.
- User-entered terminal prompts use visible-terminal handoff.
- Evidence and validation prove the outcome.
- Cleanup, retain, rollback, or offboarding is covered when relevant.

Hybrid checks:

- User-facing copy is separate from operator notes.
- Internal state and local mechanics do not leak into the user's first experience.
- Execution path, stop conditions, evidence, and validation are not hidden inside user copy.

Maintainer-facing checks:

- The runbook is as short as its risk allows.
- Higher-risk maintainer work has authority, evidence, validation, and stop conditions.
- Public-core, release, migration, and consumer-impact boundaries are explicit when applicable.

Scope checks:

- The change does not accidentally retrofit unrelated runbooks.
- Consumer-owned and module-owned runbooks are preserved unless the plan explicitly changes them.
- Examples are public-safe and use placeholders or sanitized patterns.
- Generic package-manager, runtime, and local-tool readiness guidance is centralized instead of
  copied into every module or managed runbook.
- Consumer-mode runtime setup does not rely on editable installs from managed snapshots.
