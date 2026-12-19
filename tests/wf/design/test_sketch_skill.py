from pathlib import Path


ROOT = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = ROOT / "design"
ARCHITECT = ROOT / "sketch"
FACTORY = Path(__file__).resolve().parents[3] / "plugins/wf/install/assets/factory-mode"


def phase(text: str, heading: str) -> str:
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


def test_architect_is_flat_with_brainstorm_prompt_and_no_design_internals():
    skill = (ARCHITECT / "SKILL.md").read_text()

    assert sorted(p.name for p in ARCHITECT.iterdir()) == ["SKILL.md", "brainstorm.md", "rationale-template.md", "resolve-open-questions.md"]
    assert not DESIGN.joinpath("references/runner-prompt.md").exists()
    for internal in ("design/playbooks/", "design/references/", "route `sketch`"):
        assert internal not in skill
    assert "route `spec`" not in skill
    assert "arena" not in skill.lower() and "**why**" not in skill and "`why`" not in skill


def test_ground_sharpens_then_librarian_scraps_docs_for_brainstorm():
    skill = (ARCHITECT / "SKILL.md").read_text()
    ground = phase(skill, "## Phase A")

    assert ground.index("`sharpen` skill, route `sharpen`") < ground.index("`librarian`")
    assert "glossary" in ground and "ubiquitous language" in ground
    assert "`explore` subagent" in ground
    for kind in ("ADRs", "Concepts", "architecture", "deployables", "services"):
        assert kind in ground
    assert "prose with links to the docs" in ground
    for removed in ("Delta scan", "grounding.md", "doc-goblin", "Code evidence"):
        assert removed not in skill, removed


def test_sketch_is_one_brainstorm_call_with_model_from_subagents_only():
    skill = (ARCHITECT / "SKILL.md").read_text()
    brainstorm = (ARCHITECT / "brainstorm.md").read_text()
    rationale = (ARCHITECT / "rationale-template.md").read_text()
    sketch = phase(skill, "## Phase B")

    assert "exactly one `general-purpose` agent with `brainstorm` as its `name` parameter" in sketch
    assert "`brainstorm` role's model and effort" in sketch
    assert "librarian's prose and doc links" in sketch
    assert "at most twice" in sketch
    assert brainstorm.index("`coding` skill") < brainstorm.index("`principles` skill")
    assert "architectural practices" in brainstorm and "coding style" in brainstorm
    assert "design principles" in brainstorm
    assert "Never spawn subagents" in brainstorm
    combined = "\n".join((skill, brainstorm, rationale))
    assert "Generate exactly one complete whole-shape design" in skill
    assert "Generate exactly one complete whole-shape design" in brainstorm
    assert "Exhaust the design space" in brainstorm
    for removed in (
        "at least two",
        "Design it twice",
        "## Alternatives considered",
        "Do not draft, compare, or retain alternatives",
    ):
        assert removed not in combined, removed


def test_challenge_runs_on_opposite_model_with_red_flags_and_caps_runs_at_three():
    skill = (ARCHITECT / "SKILL.md").read_text()
    challenge = phase(skill, "## Phase B")

    for principle in ("Exhaust the design space", "Screen design red flags"):
        assert f"`{principle}`" in challenge
    assert "`principles` skill" in challenge
    assert "opposite model family" in challenge
    assert "at most 3 runs" in challenge
    assert "No human checkpoint" in phase(skill, "## Phase C")
    assert "`rationale.md` under `Open questions and risks`" in challenge


def test_challenge_is_mandatory_even_with_checkpoint():
    skill = (ARCHITECT / "SKILL.md").read_text()
    challenge = phase(skill, "## Phase B")

    assert "Challenge always runs, in every mode, including checkpoint" in challenge
    assert "never replaces Challenge" in challenge
    assert "*Done when* the `challenge` skill ran on the current sketch" in challenge
    assert "Never start Phase D, hand off, freeze a task graph" in phase(skill, "## Phase C")


def test_open_questions_resolved_without_ask_user_tool():
    skill = (ARCHITECT / "SKILL.md").read_text()
    resolve = (ARCHITECT / "resolve-open-questions.md").read_text()

    assert "Run identically in both modes, before any human answer" in resolve
    assert "Never call the ask-user tool" in resolve
    assert "mark the best one `(recommended)`" in resolve
    assert "Checkpoint mode: print the open questions and risks" in resolve
    assert "Autonomous mode: take each `(recommended)` option" in resolve
    assert "[Resolve open questions](resolve-open-questions.md)" in phase(skill, "## Phase C")


def test_agree_is_opt_in():
    skill = (ARCHITECT / "SKILL.md").read_text()
    agree = phase(skill, "## Phase C")

    assert "Default: proceed directly to implementation" in agree
    assert "`design` skill" not in skill
    assert "design-only" not in skill
    implement = phase(skill, "## Phase D")
    assert "never delegate to `swarm`" in implement
    assert "architectural practices" in implement and "`principles` skill" in implement


def test_factory_uses_one_autonomous_feature_flow_and_optional_checkpoint():
    playbook = (FACTORY / "playbooks/feature.md").read_text()
    skill = (FACTORY / "SKILL.md").read_text()
    help_text = (FACTORY / "help.md").read_text()

    assert "## Interactive" not in playbook
    assert "## Auto" not in playbook
    assert "Select mode" not in playbook
    assert "arena" not in playbook.lower()
    assert "Do not request a separate one" in playbook and "Request one overall `challenge`" not in playbook
    assert "design-only" not in playbook
    assert "Run `design` skill: route `spec`" in playbook
    assert 'research the affected subsystem' not in playbook
    assert 'use `spec` mode' not in playbook
    assert playbook.index('`sketch` skill') < playbook.index('`swarm` skill')
    assert 'show absolute artifact paths after review and before the checkpoint' in playbook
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
