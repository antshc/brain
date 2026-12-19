from pathlib import Path


SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = SKILLS / "design"
PRINCIPLES = SKILLS / "principles"


def test_design_owns_only_standalone_and_wayfinder_sketch_contexts():
    router = (DESIGN / "SKILL.md").read_text()
    sketch = (DESIGN / "playbooks/sketch.md").read_text()

    assert "`architect`" not in router
    assert "playbooks/architect.md" not in router
    for context in ("Standalone", "Wayfinder"):
        assert f"**{context}**" in sketch
    assert "Candidate" not in sketch + router + (DESIGN / "references/sketch-contract.md").read_text()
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
    assert "| Screen design red flags | creating or reviewing code shape, module boundaries" in index
    assert not DESIGN.joinpath("references/red-flags.md").exists()
