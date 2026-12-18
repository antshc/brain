from __future__ import annotations

from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / "plugins/wf/skills"
GITHUB = SKILLS / "github"
WORKFLOW = (GITHUB / "tactics/stack-pr.md").read_text()


def test_github_stack_routes_to_the_only_stack_workflow():
    github_skill = (GITHUB / "SKILL.md").read_text()
    route = next(line for line in github_skill.splitlines() if "(tactics/stack-pr.md)" in line)
    assert "Split one pull request" in route and "/github stack" not in route
    assert not (SKILLS / "pr-stack" / "SKILL.md").exists()


def test_layers_are_planned_for_safe_merge_not_by_commit():
    plan = WORKFLOW.split("3. **Plan layers.**", 1)[1].split("4. **Toggle wiring.**", 1)[0]
    assert "Treat commits and task refs as hints, not boundaries" in WORKFLOW
    assert "**MUST** keep every layer safe to merge alone" in plan
    assert "a hunk may move to a different layer than its commit" in plan
    assert "existing mechanism, default off" in plan and "never invent a toggle framework" in plan
    assert "No mechanism → merge layers until each is safe" in plan


def test_source_branch_is_never_rewritten_and_top_layer_matches_it():
    assert "never rewrite it" in WORKFLOW and "fast-forward only" in WORKFLOW
    assert "tree equality" in WORKFLOW and "top layer tip and the source head" in WORKFLOW
    assert WORKFLOW.index("6. **Prove equivalence.**") < WORKFLOW.index("7. **Open PRs.**")


def test_existing_stack_markers_and_handoff_stay_compatible():
    assert "<!-- implement:aggregate SOURCE_PR_URL -->" in WORKFLOW
    assert "<!-- pr-stack:layers -->" in WORKFLOW
    assert "`stack-handoff.json`" in WORKFLOW
