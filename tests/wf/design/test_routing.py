import re
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = SKILLS / "design"
ARCHITECT = SKILLS / "architect"


def test_design_is_the_only_entry_point_for_its_routes():
    router = (DESIGN / "SKILL.md").read_text()
    assert router.split("---", 2)[1].startswith("\nname: design\n")
    assert "disable-model-invocation: true" not in router
    assert list(DESIGN.rglob("SKILL.md")) == [DESIGN / "SKILL.md"]
    for mode in ("sketch", "grill", "hld", "publish-hld", "spec", "tasks", "wayfinder", "review"):
        assert f"](playbooks/{mode}.md)" in router
        assert not (DESIGN / f"playbooks/{mode}.md").read_text().startswith("---")
    for old_name in ("grill-design", "to-spec", "to-tickets", "wayfinder", "review-design"):
        assert not (SKILLS / old_name / "SKILL.md").exists()
    assert ARCHITECT.joinpath("SKILL.md").is_file()
    assert "`architect`" not in router
    assert "Select `tasks`, `wayfinder`, or `review` only on an explicit user request" in router
    assert "ask which outcome" in router
    assert "continue the active route" in router


def test_one_shared_code_sketch_contract():
    router = (DESIGN / "SKILL.md").read_text()
    sketch = (DESIGN / "playbooks/sketch.md").read_text()
    architect = (ARCHITECT / "SKILL.md").read_text()
    runner = (ARCHITECT / "references/runner-prompt.md").read_text()
    contract = DESIGN / "references/sketch-contract.md"

    assert "Sketch](playbooks/sketch.md)" in router
    assert contract.is_file()
    assert "../references/sketch-contract.md" in sketch
    assert "Run `design` skill: route `sketch`" in architect
    assert "Run `design` skill: route `sketch`" in runner
    assert "**Candidate**" in sketch
    assert "**Standalone**" in sketch
    assert "synthesis/" in sketch
    assert "sketch/" in contract.read_text()
    assert "screen" in architect


def test_spec_accepts_both_design_packages():
    spec = (DESIGN / "playbooks/spec.md").read_text()
    assert "independently of its producer" in spec
    assert "synthesis/" in spec
    assert "scripts/bundle_artifacts.py" in spec


def test_all_design_reference_links_resolve():
    for markdown in DESIGN.rglob("*.md"):
        for target in re.findall(r"\]\(((?:\.\.?/)?(?:references|playbooks|templates)/[^)\s]+|\.\.?/[^)\s]+)\)", markdown.read_text()):
            relative, _, anchor = target.partition("#")
            path = (markdown.parent / relative).resolve()
            assert path.is_relative_to(DESIGN) or path == ARCHITECT / "SKILL.md", (markdown, target)
            assert path.is_file(), (markdown, target)
            if anchor:
                headings = re.findall(r"^#{1,6} (.+)$", path.read_text(), re.MULTILINE)
                assert anchor in {heading.lower().replace(" ", "-") for heading in headings}


def test_playbook_links_resolve_to_bundled_references_and_sections():
    for playbook in (DESIGN / "playbooks").glob("*.md"):
        for target in re.findall(r"\]\((\.\.?/[^)\s]+)\)", playbook.read_text()):
            relative, _, anchor = target.partition("#")
            path = (playbook.parent / relative).resolve()
            assert path.is_relative_to(DESIGN), target
            assert path.is_file(), target
            if anchor:
                headings = re.findall(r"^#{1,6} (.+)$", path.read_text(), re.MULTILINE)
                assert anchor in {heading.lower().replace(" ", "-") for heading in headings}
    for mode, section in (
        ("spec", "spec-publication"),
        ("tasks", "task-operations"),
        ("wayfinder", "wayfinder-operations"),
    ):
        assert f"](../references/github.md#{section})" in (DESIGN / f"playbooks/{mode}.md").read_text()


def test_wayfinder_gates_ticket_creation_and_runs_helpers_without_nesting():
    wayfinder = (DESIGN / "playbooks/wayfinder.md").read_text()
    approval = wayfinder.split("## Work item approval", 1)[1].split("\n## ", 1)[0]
    execution = wayfinder.split("## Helper execution", 1)[1].split("\n## ", 1)[0]

    assert "- Work item approval" in wayfinder
    assert "before creating the map or any map child or sub-issue and before dispatching Research" in approval
    assert "- **Create the map**: only after Work item approval." in wayfinder
    assert "- **Create a topic**: only after Work item approval." in wayfinder
    assert "- **Create a sub-issue**: only after Work item approval." in wayfinder
    assert "**MUST NOT** wrap a helper in a subagent." in execution
    assert "wide lookups via the `how` agent" in execution
    for helper in ("Research", "Challenge", "Prototype", "Code Sketch", "Grill"):
        assert f"| {helper} |" in execution
    assert "`prove` skill" not in execution
