import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_producer_route_prefers_tracked_source_over_ignored_installation():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    change_runbook = (ROOT / "docs/repo/runbooks/change-operating-kit.md").read_text(encoding="utf-8")

    assert "This repository is the Operating Kit producer" in agents
    assert "Never use the ignored consumer installation" in agents
    assert "components/" in agents and "internal/" in agents and "docs/repo/" in agents
    assert "Source\ncomponents, profiles, templates, schemas, Go packages" in change_runbook


def test_consumer_route_selects_repair_without_turning_sync_into_upgrade(tmp_path):
    binary = tmp_path / "codeheart-operating-kit"
    build = subprocess.run(
        ["go", "build", "-o", str(binary), "./cmd/codeheart-operating-kit"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert build.returncode == 0, build.stdout + build.stderr
    consumer = tmp_path / "consumer"
    init = subprocess.run(
        [str(binary), "init", str(consumer), "--project-name", "Routing-Probe"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert init.returncode == 0, init.stdout + init.stderr

    runbook = (
        consumer
        / ".codeheart/kit/docs/agent-interface/runbooks/maintain-operating-kit-installation.md"
    ).read_text(encoding="utf-8")
    agents = (consumer / "AGENTS.md").read_text(encoding="utf-8")

    assert "Compatible drift, partial installation, or same-version lock-v1 migration" in runbook
    assert "may atomically migrate a pristine compatible lock v1 to v2" in runbook
    assert "upgrade_requires_clean_legacy_v1_installation" in runbook
    assert "repair --dry-run" in runbook
    assert "sync" in runbook and "preserves the installed kit version" in runbook
    assert "Only command that may change kit version" in runbook
    assert ".codeheart/kit/docs/agent-interface/runbooks/maintain-operating-kit-installation.md" in agents


def test_low_context_planning_and_portfolio_routes_are_installed(tmp_path):
    binary = tmp_path / "codeheart-operating-kit"
    build = subprocess.run(
        ["go", "build", "-o", str(binary), "./cmd/codeheart-operating-kit"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert build.returncode == 0, build.stdout + build.stderr
    consumer = tmp_path / "consumer"
    init = subprocess.run(
        [str(binary), "init", str(consumer), "--project-name", "Routing-Probe"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert init.returncode == 0, init.stdout + init.stderr

    agents = (consumer / "AGENTS.md").read_text(encoding="utf-8")
    router = (
        consumer
        / ".codeheart/kit/docs/agent-interface/reference/operation-routing-and-dispatch.md"
    ).read_text(encoding="utf-8")
    planning = (
        consumer / ".codeheart/kit/docs/planning-workflows/README.md"
    ).read_text(encoding="utf-8")
    runbooks = consumer / ".codeheart/kit/docs/planning-workflows/runbooks"
    configure = (runbooks / "configure-portfolio-coordination.md").read_text(
        encoding="utf-8"
    )
    refresh = (runbooks / "refresh-portfolio-catalog.md").read_text(
        encoding="utf-8"
    )
    migrate = (runbooks / "migrate-plan-catalog.md").read_text(encoding="utf-8")
    draft = (runbooks / "draft-implementation-plan.md").read_text(encoding="utf-8")

    for route in [
        "configure-portfolio-coordination.md",
        "refresh-portfolio-catalog.md",
        "migrate-plan-catalog.md",
    ]:
        assert route in agents
        assert route in planning
    for route_id in [
        "planning.author-or-update",
        "portfolio.configure",
        "portfolio.refresh-and-analyze",
        "planning.migrate-catalog",
        "planning.activate-and-publish-checkpoint",
    ]:
        assert route_id in router

    assert "current cross-repo work" in router
    assert "portfolio scan --format json" in router
    assert "incomplete scan" in router
    assert "older cache is historical only" in router
    assert "member_repository_id` is required for both roles" in configure
    assert "previous complete compatible cache" in refresh
    assert "historical schema-v1/v2" in refresh
    assert "mixed_coverage_complete" in refresh
    assert "canonical_ready" in refresh
    assert "mixed-grandfathered" in refresh
    assert "E -> L -> migrate -> catalog-activate -> A -> validate" in migrate
    assert "same-content-non-owner" in migrate
    assert "deferred-active-owner" in migrate
    assert "branch deletion is not a migration precondition" in migrate
    assert "do not ask for a second push approval" in draft.lower()


def test_nested_domain_plan_probe_routes_through_reviewed_v3_before_writes():
    router = (
        ROOT
        / "components/agent-interface/managed/reference/operation-routing-and-dispatch.md"
    ).read_text(encoding="utf-8")
    catalog = (
        ROOT / "components/planning-workflows/managed/reference/plan-catalog-format.md"
    ).read_text(encoding="utf-8")
    migrate = (
        ROOT / "components/planning-workflows/managed/runbooks/migrate-plan-catalog.md"
    ).read_text(encoding="utf-8")
    combined = "\n".join([router, catalog, migrate])

    # Low-context request: "We found an old plan deep under a product package's docs;
    # make the catalog see it." The route must resolve ownership and evidence first.
    assert "planning.migrate-catalog" in router
    assert "every owned tracked `docs`\n  tree" in router
    assert "ownership/semantic ambiguity" in router
    assert "reviewed ownership/exclusions" in router
    assert "schema-v3 candidate-scoped ledger" in router
    assert "A CLI\n  `--yes` is not Git authority" in router
    assert "exact lowercase segment named\n`docs` at any depth" in catalog
    assert "supported filename **or** one genuine" in catalog
    assert "--target-discovery-version 2" in migrate
    assert "--target-catalog-mode canonical" in migrate
    assert "plans catalog-activate" in migrate
    assert "E -> L -> migrate -> catalog-activate -> A -> validate" in migrate
    assert "route selection before Git/provider actions" in router
    assert "no `owned_roots` setting" in catalog
    assert "set shared config to `mixed`" not in combined


def test_migration_route_preserves_branches_and_fails_closed_on_review_drift():
    router = (
        ROOT
        / "components/agent-interface/managed/reference/operation-routing-and-dispatch.md"
    ).read_text(encoding="utf-8")
    migrate = (
        ROOT / "components/planning-workflows/managed/runbooks/migrate-plan-catalog.md"
    ).read_text(encoding="utf-8")
    catalog = (
        ROOT / "components/planning-workflows/managed/reference/plan-catalog-format.md"
    ).read_text(encoding="utf-8")
    register = (
        ROOT / "components/planning-workflows/managed/runbooks/maintain-plan-register.md"
    ).read_text(encoding="utf-8")
    combined = "\n".join([router, migrate, catalog, register])

    for disposition in [
        "same-content-non-owner",
        "incorporated-history-non-owner",
        "deferred-active-owner",
        "active-owner",
        "blocking",
    ]:
        assert disposition in combined
    for contract in [
        "schema-v3",
        "Git 2.43 or newer",
        "handle-tooling-readiness.md",
        "remote-aware",
        "mixed-grandfathered",
        "incremental_migration_required",
        "mixed_coverage_complete",
        "canonical_ready",
        "direct canonical activation remains zero-gap",
        "E -> L -> migrate -> catalog-activate -> A -> validate",
        "structured blocker",
    ]:
        assert contract.lower() in combined.lower()

    assert "Merged-pull-request state may corroborate" in catalog
    assert "never supplies the sole\noffline proof" in catalog
    assert "branch deletion is neither the primary remedy nor granted authority" in router
    assert "Plan-catalog migration,\nclearance, deferral, and activation never authorize a register edit" in register
    assert "--yes` is not Git authority" in router


def test_activation_route_grants_only_plan_checkpoint_normal_push():
    draft = (
        ROOT / "components/planning-workflows/managed/runbooks/draft-implementation-plan.md"
    ).read_text(encoding="utf-8")
    execute = (
        ROOT / "components/planning-workflows/managed/runbooks/execute-implementation-plan.md"
    ).read_text(encoding="utf-8")
    router = (
        ROOT
        / "components/agent-interface/managed/reference/operation-routing-and-dispatch.md"
    ).read_text(encoding="utf-8")
    combined = "\n".join([draft, execute, router])

    assert "do not ask for a second push approval" in draft.lower()
    assert "plan-only branch/use/commit/normal-push" in router
    assert "without waiting for a PR or merge" in execute
    for excluded in [
        "unrelated dirty files",
        "PR creation",
        "merge",
        "release",
        "force-push",
        "branch deletion",
        "destructive Git",
        "ambiguous",
        "auth failure",
        "policy rejection",
        "rejected normal push",
    ]:
        assert excluded.lower() in combined.lower()
    assert "do not bypass the rejection" in execute.lower()


def test_new_coordination_runbooks_have_complete_execution_contracts():
    runbook_root = ROOT / "components/planning-workflows/managed/runbooks"
    for name in [
        "configure-portfolio-coordination.md",
        "refresh-portfolio-catalog.md",
        "migrate-plan-catalog.md",
    ]:
        text = (runbook_root / name).read_text(encoding="utf-8")
        for field in [
            "Audience:",
            "Intent:",
            "Success:",
            "Agent judgment boundary:",
            "Stop boundary:",
            "Source",
            "Inputs",
            "Preconditions",
            "Execution lane",
            "Approval boundary",
            "Stop Conditions",
            "Evidence And Validation",
            "Recovery",
        ]:
            assert field in text, (name, field)


def test_portfolio_configure_runbook_states_exact_scaffold_replacement_boundary():
    source = (
        ROOT
        / "components/planning-workflows/managed/runbooks/configure-portfolio-coordination.md"
    ).read_text(encoding="utf-8")
    packaged = (
        ROOT
        / "src/codeheart_operating_kit/resources/components/planning-workflows/managed/runbooks/configure-portfolio-coordination.md"
    ).read_text(encoding="utf-8")

    assert source == packaged
    assert "byte-exact untouched overlay placeholder" in source
    assert "README and repository-owned overlay bytes\nare preserved" in source
    assert "no other existing scaffold bytes\n   will change" in source
    assert "existing scaffolds are byte-preserved" not in source


def test_semantic_plan_reference_does_not_require_a_legacy_register_number():
    reference = (
        ROOT / "components/planning-workflows/managed/reference/plan-catalog-format.md"
    ).read_text(encoding="utf-8")
    router = (
        ROOT / "components/agent-interface/managed/reference/operation-routing-and-dispatch.md"
    ).read_text(encoding="utf-8")

    for field in ["title", "kind", "semantic ID", "family", "canonical path"]:
        assert field.lower() in reference.lower()
    assert "legacy_aliases" in reference
    assert "planning.author-or-update" in router
    assert "planning.migrate-catalog" in router


def test_activation_checkpoint_publishes_only_planning_paths_to_local_remote(tmp_path):
    repository = tmp_path / "repository"
    remote = tmp_path / "remote.git"
    repository.mkdir()

    def git(*args, cwd=repository):
        result = subprocess.run(
            ["git", *args], cwd=cwd, text=True, capture_output=True, check=False
        )
        assert result.returncode == 0, result.stdout + result.stderr
        return result.stdout.strip()

    git("init", "--bare", str(remote), cwd=tmp_path)
    git("init", "-b", "main")
    git("config", "user.email", "activation-probe@example.invalid")
    git("config", "user.name", "Activation Probe")
    plan = repository / "docs/repo/plans/example/example_implementation_doc.md"
    log = repository / "docs/repo/plans/example/example_execution_log.md"
    code = repository / "src/application.txt"
    plan.parent.mkdir(parents=True)
    code.parent.mkdir(parents=True)
    plan.write_text("Status: draft\n", encoding="utf-8")
    log.write_text("Status: pending\n", encoding="utf-8")
    code.write_text("baseline\n", encoding="utf-8")
    git("add", ".")
    git("commit", "-m", "Baseline")
    git("remote", "add", "origin", str(remote))
    git("push", "-u", "origin", "main")
    git("checkout", "-b", "codex/example-plan")

    plan.write_text("Status: active\n", encoding="utf-8")
    log.write_text("Status: active\n", encoding="utf-8")
    code.write_text("unrelated worktree change\n", encoding="utf-8")
    git("add", str(plan.relative_to(repository)), str(log.relative_to(repository)))
    git("commit", "-m", "Activate example plan")
    git("push", "-u", "origin", "codex/example-plan")

    assert git("show", "origin/codex/example-plan:" + plan.relative_to(repository).as_posix()) == "Status: active"
    assert git("show", "origin/codex/example-plan:" + log.relative_to(repository).as_posix()) == "Status: active"
    assert git("show", "origin/codex/example-plan:" + code.relative_to(repository).as_posix()) == "baseline"
    assert "src/application.txt" in git("status", "--short")
    assert not git("for-each-ref", "--format=%(refname)", "refs/remotes/origin").endswith("refs/pull")


def test_adversarial_branch_fixture_covers_non_execution_and_safety_cases():
    fixture = json.loads(
        (
            ROOT
            / "tests/fixtures/portfolio/adversarial-branch/branch-tree.json"
        ).read_text(encoding="utf-8")
    )
    kinds = {entry["kind"] for entry in fixture["entries"]}
    assert kinds == {
        "executable-plan-adjacent-file",
        "git-hook",
        "malformed-metadata",
        "path-traversal-name",
        "oversized-metadata",
        "secret-like-placeholder",
    }
    assert all(entry["must_execute"] is False for entry in fixture["entries"])
    assert fixture["secret_policy"] == "placeholder-only-never-capture"


def test_cross_tool_coordination_routes_are_installed_and_optional(tmp_path):
    binary = tmp_path / "codeheart-operating-kit"
    build = subprocess.run(
        ["go", "build", "-o", str(binary), "./cmd/codeheart-operating-kit"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert build.returncode == 0, build.stdout + build.stderr
    consumer = tmp_path / "consumer"
    init = subprocess.run(
        [str(binary), "init", str(consumer), "--project-name", "Coordination-Probe"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert init.returncode == 0, init.stdout + init.stderr

    kit = consumer / ".codeheart/kit/docs"
    agents = (consumer / "AGENTS.md").read_text(encoding="utf-8")
    coordination = (kit / "agent-interface/reference/agent-task-coordination.md").read_text(encoding="utf-8")
    runbook = (kit / "agent-interface/runbooks/coordinate-cross-tool-task.md").read_text(encoding="utf-8")
    execute = (kit / "planning-workflows/runbooks/execute-implementation-plan.md").read_text(encoding="utf-8")
    review = (kit / "planning-workflows/runbooks/review-planning-document.md").read_text(encoding="utf-8")
    claude = (kit / "agent-interface/reference/claude-code-task-operations.md").read_text(encoding="utf-8")
    codex = (kit / "agent-interface/reference/codex-task-operations.md").read_text(encoding="utf-8")

    # Managed root route -> generic coordination -> optional cross-tool runbook.
    assert "agent-task-coordination.md" in agents
    assert "../runbooks/coordinate-cross-tool-task.md" in coordination
    assert "otherwise\ncontinue with the current tool" in coordination
    assert (kit / "agent-interface/templates/agent-coordination-reference.md").exists()
    assert not (consumer / "docs/repo/reference/agent-coordination.md").exists()
    assert '"<verified helper path>" coordination invoke-claude' in runbook
    # The relay forwards through the installed workflow instead of retyping arguments or status.
    forwarder = kit / "agent-interface/scripts/forward-prepared-message.js"
    assert forwarder.read_bytes() == (ROOT / "components/agent-interface/managed/scripts/forward-prepared-message.js").read_bytes()
    assert "run the forwarder loader below once" in runbook
    assert "do not read, retype or send message arguments yourself and do not run record-delivery" in runbook
    assert "scripts/forward-prepared-message.js" in codex
    contract = (kit / "agent-interface/reference/cross-tool-coordination-contract.md").read_text(encoding="utf-8")
    assert "<!-- forwarder-loader -->" in contract
    # Check the links where operators read them, using the existing fresh installation.
    draft = (kit / "planning-workflows/runbooks/draft-implementation-plan.md").read_text(encoding="utf-8")
    authoring = (kit / "agent-interface/reference/runbook-authoring-standard.md").read_text(encoding="utf-8")
    for heading, planning, references in [
        ("Verification And Additional Review", [draft, execute, review], [contract]),
        ("Delegated Decisions And Escalation", [execute], [authoring]),
    ]:
        assert f"### {heading}\n" in coordination
        target = "agent-task-coordination.md#" + heading.lower().replace(" ", "-")
        for guide in planning:
            assert f"](../../agent-interface/reference/{target})" in guide
        for guide in references:
            assert f"]({target})" in guide
        assert f"](../reference/{target})" in runbook
    assert "never resends, edits records, deletes a claim or switches tool or recipient" in contract
    assert "does not\n   prove that the relay's `PATH` resolves the same helper" in runbook
    for section in ["Audience: hybrid", "## User-Facing Flow", "## Operator Notes", "## Execution Path", "## Stop Conditions", "## Evidence And Validation"]:
        assert section in runbook, section
    help_result = subprocess.run([str(binary), "coordination", "invoke-claude", "--help"], text=True, capture_output=True, check=False)
    assert help_result.returncode == 0 and "--request REQUEST" in help_result.stdout

    # Native goals are the default for implementation plans in the generic route and both tools.
    assert "## Native Goal Commissioning" in execute
    assert "## Native Goal By Default" in coordination
    assert "uses `/goal` by default" in claude
    assert "uses Goal mode by default" in codex
    assert "Use it only on explicit request" not in claude

    # A consumer-owned reference created by guided opt-in survives repair and sync.
    reference = consumer / "docs/repo/reference/agent-coordination.md"
    reference.parent.mkdir(parents=True, exist_ok=True)
    reference.write_text("custom coordination arrangement\n", encoding="utf-8")
    for command in (["repair", str(consumer)], ["sync", str(consumer)]):
        result = subprocess.run([str(binary), *command], text=True, capture_output=True, check=False)
        assert result.returncode == 0, result.stdout + result.stderr
    assert reference.read_text(encoding="utf-8") == "custom coordination arrangement\n"

    # Discussion-stage reviews are reported before amendment.
    assert "## Coordinator Boundary" in review
    assert "is not user approval" in review


def test_commissioning_agent_is_primary_reviewer_across_installed_routes():
    root = ROOT / "src/codeheart_operating_kit/resources/components"
    execute = (root / "planning-workflows/managed/runbooks/execute-implementation-plan.md").read_text(encoding="utf-8")
    coordination = (root / "agent-interface/managed/reference/agent-task-coordination.md").read_text(encoding="utf-8")
    contract = (root / "agent-interface/managed/reference/cross-tool-coordination-contract.md").read_text(encoding="utf-8")
    runbook = (root / "agent-interface/managed/runbooks/coordinate-cross-tool-task.md").read_text(encoding="utf-8")
    flat = {name: " ".join(text.split()) for name, text in {
        "execute": execute, "coordination": coordination, "contract": contract, "runbook": runbook,
    }.items()}

    # Ordinary commissioner review: the commissioning agent examines the work and owns acceptance.
    assert "The commissioning agent (the director or coordinator that commissioned the work) is the primary reviewer and owns acceptance." in flat["execute"]
    assert "Forwarding another agent's verdict without examining the work does not discharge primary review." in flat["execute"]
    assert "The commissioning agent is the primary reviewer and owns acceptance." in flat["coordination"]
    assert "primary review of delivered work" in flat["contract"]
    assert "You are the primary reviewer" in flat["runbook"]
    assert "Another full technical review is not required for every task." in flat["execute"]

    # Only discretionary reviews depend on a gap in the simplest reliable check.
    assert "Keep all reviewers and independence requirements" in flat["coordination"]
    assert "Prefer the simplest existing check" in flat["coordination"]
    assert "material uncertainty that the reviewer can resolve" in flat["coordination"]
    assert "no new form, reporting step or approval" in flat["coordination"]
    assert "Keep acceptance pending while a required review or material question remains open" in flat["execute"]
    assert "assesses the additional reviewer's findings itself and still decides acceptance" in flat["execute"]

    # A safety stop preserves recovery authority and incident duties.
    assert "safety stop does not by itself require higher approval" in flat["coordination"]
    assert "required incident notifications immediately" in flat["coordination"]
    assert "Escalate before protection lapses" in flat["coordination"]

    # Authorship conflict: self-review is never called independent.
    assert "an agent checking its own implementation performs self-review and must call it that, never independent review" in flat["execute"]
    assert "Checking one's own implementation is self-review, never independent review." in flat["coordination"]

    # Tool-neutral and no model default imposed on the commissioner.
    assert "This default never dictates the commissioning agent's own model." in flat["execute"]
    assert "a Codex director can review a Claude implementer's work directly" in flat["coordination"]
    for removed in [
        "use one independent read-only reviewer when the active environment",
        "Use the same default model and reasoning mode as the implementing agent unless the user requests",
        "Use one independent source review at the planned meaningful checkpoint",
    ]:
        assert removed not in flat["execute"] and removed not in flat["coordination"], removed
