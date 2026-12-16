from pathlib import Path


ROOT = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = ROOT / "design"
FACTORY = Path(__file__).resolve().parents[3] / "plugins/wf/install/assets/factory-mode"


def test_architect_checkpoint_is_opt_in_and_implementation_is_default():
    skill = (DESIGN / "SKILL.md").read_text()
    design = (DESIGN / "playbooks/architect.md").read_text()

    assert "checkpoint" in skill
    assert "**Default: no checkpoint.** Continue to Phase D automatically" in design
    assert "design-only handoff" in design
    assert "run *Spec handoff* instead" in design
    assert "## Phase D: Hand off" not in design and "implementation-plan.md" not in design
    assert "- **accept**: no corrections; continue to implementation" in design
    assert "- **handoff**: create the spec from this sketch" in design
    handoff = design.split("## Spec handoff", 1)[1].split("\n## ", 1)[0]
    assert "using route `spec`*" in handoff and "`caller-auto`" in handoff
    implement = design.split("## Phase D: Implement against the sketch", 1)[1].split("\n## ", 1)[0]
    assert "never delegate to `swarm`" in implement
    assert "**Checkpoint requested by the user:**" in design
    assert "stop and wait for the user" in design


def test_architect_grounds_in_repo_docs_before_code_research():
    skill = (DESIGN / "SKILL.md").read_text()
    design = (DESIGN / "playbooks/architect.md").read_text()
    runner = (DESIGN / "references/runner-prompt.md").read_text()
    scan = (DESIGN / "references/repo-docs-scan.md").read_text()

    assert "](references/repo-docs-scan.md)" in skill
    phase_a = design.split("## Phase A", 1)[1].split("\n## ", 1)[0]
    assert phase_a.index("repo-docs-scan.md") < phase_a.index("`research` skill")
    assert "docs-index.md" in design.split("## Phase B", 1)[1].split("\n## ", 1)[0]
    assert "docs-index.md" in runner and "docs-index.md" in skill
    assert "**Docs vs code drift.**" in phase_a
    assert "`explore`" in phase_a and "`docs-explorer`" in phase_a
    assert "**After user answers.**" in phase_a and "Delta scan" in scan
    assert "never reload" in phase_a and "docs/building-blocks" in scan
    assert "contradicts docs" in phase_a
    assert "## Docs basis" in (DESIGN / "references/rationale.template.md").read_text()
    assert "ADR" in (DESIGN / "references/rationale.template.md").read_text()
    for stale in (skill, design, runner, scan, (DESIGN / "references/evidence-routing.md").read_text()):
        assert "grounding-docs.md" not in stale and "docs-scanner" not in stale
    assert "docs basis" in (DESIGN / "references/sketch-contract.md").read_text()
    for kind in ("ARCHITECTURE", "GLOSSARY", "DEPLOY", "AGENTS.md", "docs/adr"):
        assert kind in scan

    phase_b = design.split("## Phase B", 1)[1].split("\n## ", 1)[0]
    assert "`Reuse before reinventing`" in phase_b
    assert "closest candidate and its semantic incompatibility" in phase_b


def test_evidence_corrections_do_not_require_approval_without_checkpoint():
    evidence = (DESIGN / "references/evidence-routing.md").read_text()

    assert "without checkpoint" in evidence.lower()
    assert "with checkpoint" in evidence.lower()
    assert "review-log.md" in evidence


def test_factory_uses_one_autonomous_feature_flow_and_optional_checkpoint():
    playbook = (FACTORY / "playbooks/feature.md").read_text()
    skill = (FACTORY / "SKILL.md").read_text()
    help_text = (FACTORY / "help.md").read_text()

    assert "## Interactive" not in playbook
    assert "## Auto" not in playbook
    assert "Select mode" not in playbook
    assert "arena" not in playbook.lower()
    assert "Request one overall `challenge-this`" in playbook
    assert "design-only handoff" in playbook
    assert "Forward `checkpoint` only when explicitly requested" in playbook
    assert 'research the affected subsystem' not in playbook
    assert 'use `spec` mode' not in playbook
    assert playbook.index('route `architect`') < playbook.index('`swarm` skill')
    assert 'show absolute artifact paths after review and before any checkpoint' in playbook
    assert "Auto adds" not in skill
    assert "architect auto" not in help_text
    assert "architect` vs `architect auto" not in help_text
    assert "Auto Address/Diagnose" not in (FACTORY / "references/post-implementation.md").read_text()


def test_design_playbook_does_not_route_to_feature():
    playbook = (FACTORY / "playbooks/design.md").read_text()
    assert "`feature` playbook" not in playbook
    assert "`architect` playbook" not in playbook
    assert "Next:" not in playbook

    review = (ROOT / "review/playbooks/code.md").read_text()
    assert "Feature playbook" not in review
    assert "Architect playbook" not in review
    assert "Workflow invocation:" not in review

def test_removed_factory_playbooks_have_no_stale_links():
    skill = (FACTORY / "SKILL.md").read_text()
    help_text = (FACTORY / "help.md").read_text()

    for name in ("investigation", "prototype", "refactoring"):
        assert not (FACTORY / f"playbooks/{name}.md").exists()
        assert f"playbooks/{name}.md" not in skill

    assert "/factory-mode prototype" not in help_text
    assert " investigation      " not in help_text
    assert " refactoring        " not in help_text
