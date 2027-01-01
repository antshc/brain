from pathlib import Path


SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = SKILLS / "design"
PRINCIPLES = SKILLS.parent / "install/assets/principles"


def test_design_has_no_sketch_playbook():
    router = (DESIGN / "SKILL.md").read_text()

    assert "playbooks/architect.md" not in router
    assert "playbooks/sketch.md" not in router
    assert not (DESIGN / "playbooks/sketch.md").exists()
    assert "sketch" not in (DESIGN / "playbooks/tasks.md").read_text().lower()


def test_red_flags_are_reusable_principles_without_workflow_copy():
    principle = PRINCIPLES.joinpath("engineering/module-design.md").read_text()
    index = (PRINCIPLES / "SKILL.md").read_text()

    assert principle.startswith("# Module design\n\n"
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
    assert "| Module design | modules, interfaces, classes, ownership" in index
    assert not DESIGN.joinpath("references/red-flags.md").exists()
