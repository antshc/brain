from pathlib import Path

import pytest


SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
ROOT = SKILLS / "co-author"


@pytest.mark.parametrize("route", ["story", "task", "bug"])
def test_routes_disclose_their_procedure_and_template(route):
    entry = (ROOT / "SKILL.md").read_text()
    assert f"](playbooks/{route}.md)" in entry
    assert f"](templates/{route}-template.md)" in entry
    assert (ROOT / f"playbooks/{route}.md").is_file()
    assert (ROOT / f"templates/{route}-template.md").is_file()


def test_work_normalization_preserves_sources_and_technical_evidence():
    entry = (ROOT / "references/artifacts.md").read_text()
    requirements = (ROOT / "references/requirements.md").read_text()
    assert "normalize" not in (ROOT / "SKILL.md").read_text().split("argument-hint", 1)[0].lower()
    for phrase in ("verbatim", "structural relocation", "reproduction", "normalize"):
        assert phrase in entry
    for phrase in ("story outcomes", "task acceptance criteria", "Bug expected behavior",
                   "domain glossary", "Preserve the hierarchy", "actual observations",
                   "Never invent"):
        assert phrase in requirements
    assert "Story, Task, Bug, Spec, HLD and TOI" in entry


def test_story_renders_supplied_feature_and_functional_slice_verbatim():
    playbook = (ROOT / "playbooks/story.md").read_text()
    template = (ROOT / "templates/story-template.md").read_text()
    header = template.split("```text", 1)[1].split("**Requirements:**", 1)[0]
    render_rule = playbook.split("**Render.**", 1)[1].split("\n", 1)[0]
    assert "one Functional slice and Deployable" in playbook.splitlines()[2]
    assert playbook.index("supplied Feature") < playbook.index("**Criteria.**")
    for label in ("Feature", "Functional slice"):
        assert label in render_rule
        field = next(line for line in header.splitlines() if line.startswith(f"**{label}:**"))
        assert "verbatim supplied" in field
    assert "verbatim" in render_rule
    assert header.index("**Title:**") < header.index("**Feature:**")
    assert header.index("**Feature:**") < header.index("**Functional slice:**")
    assert "Acceptance Criteria" in template


def test_story_and_bug_behavior_openings_reject_generated_shared_lead_ins():
    requirements = (ROOT / "references/requirements.md").read_text()
    guard = requirements.split("## The rule", 1)[1].split("\n## ", 1)[0]
    for output in ("Story Acceptance Criteria", "Bug Expected Results"):
        assert output in guard
    assert "behavior/entity or condition" in guard
    for lead_in in ("The system", "The application", "The service", "It must"):
        assert f"`{lead_in}`" in guard
    assert "generated" in guard
    assert "protected caller wording" in guard


def test_task_affected_layers_and_modules_render_collapsed():
    template = (ROOT / "templates/task-template.md").read_text()
    section = template.split("## Affected layers & modules", 1)[1].split("\n## ", 1)[0]
    assert section.startswith(
        "\n\n<details>\n"
        "<summary>Affected layers & modules</summary>\n\n"
    )
    assert "<affected-layers-rule>" in section
    assert "- {{layerOrModuleName}}: {{crossModuleDependencyRule}}" in section
    assert section.endswith("\n</details>\n")


def test_design_tasks_delegates_one_task_to_the_work_author():
    tasks = (SKILLS / "design/playbooks/tasks.md").read_text()
    publication = tasks.split("### 5. Publish tasks\n", 1)[1].split("\n## ", 1)[0]
    assert "route `task`, draft and update task descriptions*, once per slice" in publication
    assert "`co-author` skill" in publication
