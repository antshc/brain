from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
SKILL = (REPO / "plugins/wf/skills/pr-stack/SKILL.md").read_text()


def test_layers_are_planned_for_safe_merge_not_by_commit():
    plan = SKILL.split("3. **Plan layers.**", 1)[1].split("4. **Toggle wiring.**", 1)[0]
    assert "Treat commits and task refs as hints, not boundaries" in SKILL
    assert "**MUST** keep every layer safe to merge alone" in plan
    assert "a hunk may move to a different layer than its commit" in plan
    assert "existing mechanism, default off" in plan and "never invent a toggle framework" in plan
    assert "No mechanism → merge layers until each is safe" in plan


def test_source_branch_is_never_rewritten_and_top_layer_matches_it():
    assert "never rewrite it" in SKILL and "fast-forward only" in SKILL
    assert "Tree equality" in SKILL and "top layer tip and the source head" in SKILL
    assert SKILL.index("6. **Prove equivalence.**") < SKILL.index("7. **Open PRs.**")

