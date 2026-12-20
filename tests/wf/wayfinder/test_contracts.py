from pathlib import Path

SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
ROOT = SKILLS / "wayfinder"
ENTRY = (ROOT / "SKILL.md").read_text()
HLD = (ROOT / "references/hld.md").read_text()
RESEARCH = (ROOT / "references/research.md").read_text()
TOPICS = (ROOT / "references/topic-types.md").read_text()


def test_standalone_modes_and_resume():
    assert "name: wayfinder" in ENTRY
    assert "references/hld.md" in ENTRY and "references/research.md" in ENTRY
    assert "exactly one mode reference" in ENTRY
    assert "Mode: <hld | research>" in ENTRY
    assert "conflicting explicit mode" in ENTRY
    for skill in ("design", "research"):
        assert not (SKILLS / skill / "wayfinder").exists()
        assert "| `wayfinder` |" not in (SKILLS / skill / "SKILL.md").read_text()
    assert not (SKILLS / "design/playbooks/wayfinder.md").exists()


def test_modes_keep_authoring_and_interviews_separate():
    assert "`design` skill" in HLD and "route `hld`" in HLD
    assert "`polish` skill: route `research`" in RESEARCH
    assert "Research and Experiment only" in RESEARCH
    assert "MUST NOT invoke Design" in RESEARCH
    assert "docs/ongoing/<initiative-slug>-research.md" in RESEARCH
    assert "docs/ongoing/<initiative-slug>.md" in HLD
    assert not list(ROOT.rglob("*.template.md"))
    assert "Code Sketch" not in ENTRY + TOPICS + HLD


def test_wayfinder_gates_ticket_creation_and_runs_helpers_without_nesting():
    wayfinder = ENTRY
    approval = wayfinder.split("## Work item approval", 1)[1].split("\n## ", 1)[0]
    execution = wayfinder.split("## Helper execution", 1)[1].split("\n## ", 1)[0]

    assert "- Work item approval" in wayfinder
    assert "before creating the map or any map child or sub-issue and before dispatching Research" in approval
    assert "- **Create the map**: only after Work item approval." in wayfinder
    assert "- **Create a topic**: only after Work item approval." in wayfinder
    assert "- **Create a sub-issue**: only after Work item approval." in wayfinder
    assert "**MUST NOT** wrap a helper in a subagent." in execution
    assert "mode reference" in execution
    for helper in ("Research", "Challenge", "Prototype"):
        assert f"| {helper} |" in execution
    assert "`prove` skill" not in execution
