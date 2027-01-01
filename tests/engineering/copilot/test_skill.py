from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SKILL = REPO / "skills/engineering/copilot"


def section(text: str, heading: str) -> str:
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


def flattened(text: str) -> str:
    return " ".join(text.split())


def test_skill_contains_only_expected_local_contract_files() -> None:
    assert sorted(path.relative_to(SKILL).as_posix() for path in SKILL.rglob("*")) == [
        "SKILL.md",
        "rationale-template.md",
        "resolve-open-questions.md",
        "sharpen.md",
        "sketch-prompt.md",
    ]
    assert (SKILL / "SKILL.md").read_text().startswith("---\nname: copilot\n")


def test_sharpen_instructions_are_embedded() -> None:
    skill = (SKILL / "SKILL.md").read_text()
    sharpen = (SKILL / "sharpen.md").read_text()

    assert "[Sharpen instructions](sharpen.md)" in skill
    assert "Use `sharpen` skill" not in skill
    assert "Restate internally" in sharpen
    assert "Return only the rewritten prompt" in sharpen


def test_fill_gaps_pass_is_removed() -> None:
    combined = "\n".join(path.read_text() for path in SKILL.rglob("*.md"))

    assert "**Fill design gaps.**" not in combined
    assert "opposite model family" not in combined
    assert "Skip Fill design gaps" not in combined
    assert "opposite-family" not in combined


def test_checkpoint_is_default_and_autonomous_is_explicit() -> None:
    skill = (SKILL / "SKILL.md").read_text()
    resolve = (SKILL / "resolve-open-questions.md").read_text()
    rationale = (SKILL / "rationale-template.md").read_text()
    agree = section(skill, "## Phase C")

    assert "human checkpoint is the default" in agree
    assert "wait for the human before Phase D" in agree
    assert "Skip the checkpoint only when the caller explicitly requests" in flattened(
        agree
    )
    assert "Default: proceed directly to implementation" not in skill
    assert "Checkpoint mode (default)" in resolve
    assert "Autonomous mode (explicit opt-in)" in resolve
    assert "after the default Phase C checkpoint" in rationale


def test_skill_runs_grounding_and_sketching_in_the_caller() -> None:
    skill = (SKILL / "SKILL.md").read_text()
    prompt = (SKILL / "sketch-prompt.md").read_text()

    assert "**Ground.**" in section(skill, "## Phase A")
    assert "Follow the [Sketch prompt]" in section(skill, "## Phase B")
    assert "grounding findings and evidence links" in flattened(
        section(skill, "## Phase B")
    )
    assert "Produce the one design package for the caller's task" in prompt
    assert "Use `practices` skill" not in prompt
    assert "Use `principles` skill" in section(skill, "## Phase B")
    assert "Use `principles` skill" not in prompt
    assert "Caller's usage first" in prompt
    assert "Generate exactly one complete whole-shape design" in prompt


def test_skill_has_one_full_flow() -> None:
    skill = (SKILL / "SKILL.md").read_text()

    assert "simple-design.md" not in skill
    assert "Simple design" not in skill
    assert "Full flow only" not in skill
    assert not (SKILL / "simple-design.md").exists()


def test_open_questions_run_in_the_caller_without_external_skills() -> None:
    combined = "\n".join(path.read_text() for path in SKILL.rglob("*.md"))
    resolve = (SKILL / "resolve-open-questions.md").read_text()

    assert "`research` skill" not in combined
    assert "`challenge` skill" not in combined
    assert "design risk" not in combined.lower()
    assert "Resolve questions" in resolve
    assert "Inspect the repository and governing docs directly" in resolve


def test_skill_does_not_use_explore_or_brainy_agents() -> None:
    combined = "\n".join(path.read_text() for path in SKILL.rglob("*.md")).lower()

    for term in ("explore", "brainy", "subagent", "subagents"):
        assert term not in combined
    assert "in the caller" not in combined
    assert not (SKILL / "subagents.md").exists()


def test_skill_invokes_principles_with_contextual_triggers() -> None:
    skill = (SKILL / "SKILL.md").read_text()
    prompt = (SKILL / "sketch-prompt.md").read_text()
    combined = "\n".join(path.read_text() for path in SKILL.rglob("*.md"))
    sketch = section(skill, "## Phase B")
    implement = section(skill, "## Phase D")
    scrap = section(skill, "## Phase E")

    assert combined.count("Use `principles` skill:") == 1
    assert "`practices` skill" not in combined
    assert "all applicable engineering principles, architecture profiles and language conventions" in sketch
    assert "shape data, types, module ownership, interfaces, contracts, reuse and concurrent state" in sketch
    assert "Reassess when scope or phase changes" in sketch
    assert sketch.index("Use `principles` skill:") < sketch.index("Follow the [Sketch prompt]")
    assert "Apply principles and component conventions to implementation, refactoring, regression diagnosis and behavioral verification" in implement
    assert "Apply principles to reassess failed assumptions, domain ownership and architectural complexity" in scrap
    assert "Use `principles` skill:" not in prompt
    for name in (
        "Domain modeling",
        "Module design",
        "Boundary discipline",
        "Type system discipline",
        "Reuse before reinventing",
        "State management",
        "Structural guards",
        "Incremental evolution",
        "Behavioral verification",
        "Fix root causes",
    ):
        assert f"**{name}" not in combined
