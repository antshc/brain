from pathlib import Path


SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
ARCHITECT = SKILLS / "architect"
DESIGN = SKILLS / "design"
PRINCIPLES = SKILLS / "principles"


def test_architect_owns_orchestration_and_keeps_design_internals_private():
    skill = (ARCHITECT / "SKILL.md").read_text()

    assert ARCHITECT.joinpath("references/runner-prompt.md").is_file()
    assert ARCHITECT.joinpath("references/repo-docs-scan.md").is_file()
    assert ARCHITECT.joinpath("references/evidence-routing.md").is_file()
    assert not DESIGN.joinpath("playbooks/architect.md").exists()
    assert not DESIGN.joinpath("references/runner-prompt.md").exists()
    assert not DESIGN.joinpath("references/repo-docs-scan.md").exists()
    assert not DESIGN.joinpath("references/evidence-routing.md").exists()

    for internal in (
        "design/playbooks/",
        "design/references/sketch-contract.md",
        "design/references/rationale.template.md",
    ):
        assert internal not in skill

    assert "Run `design` skill: route `sketch`" in skill
    assert "Run `design` skill: route `spec`" in skill
    assert "Revise or reject the sketch when a red flag is found." in skill
    assert "Screen designs and code sketches for these red flags." not in skill


def test_design_owns_candidate_standalone_and_wayfinder_sketch_contexts():
    router = (DESIGN / "SKILL.md").read_text()
    sketch = (DESIGN / "playbooks/sketch.md").read_text()

    assert "`architect`" not in router
    assert "playbooks/architect.md" not in router
    for context in ("Candidate", "Standalone", "Wayfinder"):
        assert f"**{context}**" in sketch
    assert "Principles" in sketch
    assert "Screen design red flags" in sketch
    assert "Run `architect` skill" not in sketch


def test_red_flags_are_reusable_principles_without_workflow_copy():
    principle = PRINCIPLES.joinpath("principles/screen-design-red-flags.md").read_text()
    index = (PRINCIPLES / "SKILL.md").read_text()

    assert principle.startswith("# Screen design red flags\n\n"
                                "Screen designs and code sketches for these red flags.\n")
    for check in (
        "Shallow module",
        "Information leakage",
        "Temporal decomposition",
        "Pass-through method",
        "Split ownership",
        "Two ways to do one task",
        "Importable internals",
        "Hand-synced list",
    ):
        assert f"## {check}" in principle
    for workflow_word in ("Architect", "Candidate", "rationale.md", "sketch/"):
        assert workflow_word not in principle
    assert "Screen design red flags | creating or reviewing code shape, module boundaries or interfaces" in index
    assert not DESIGN.joinpath("references/red-flags.md").exists()


def test_architect_preserves_retry_correction_scrap_and_package_contracts():
    skill = (ARCHITECT / "SKILL.md").read_text()

    assert "Spawn exactly one initial runner" in skill
    assert "spawn a fresh runner" in skill and "at most twice" in skill
    assert "Corrections → Delta scan" in skill
    assert "### Phase E: Scrap" in skill
    assert "Return to Phase B with a fresh runner" in skill
    assert "`<repo-root>/tmp/design-<slug>/`" in skill
    for artifact in (
        "synthesis/",
        "synthesis/sketch/",
        "synthesis/`",
        "module-map.md",
        "rationale.md",
    ):
        assert artifact in skill
    assert "Spec accepts a completed accepted package independently of its producer" in skill
