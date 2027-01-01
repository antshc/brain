from pathlib import Path


ROOT = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
DESIGN = ROOT / "design"
ARCHITECT = ROOT / "sketch"
FACTORY = Path(__file__).resolve().parents[3] / "plugins/wf/install/assets/factory-mode"


def phase(text: str, heading: str) -> str:
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


def test_architect_is_flat_with_brainy_prompt_and_no_design_internals():
    skill = (ARCHITECT / "SKILL.md").read_text()

    assert sorted(p.name for p in ARCHITECT.iterdir()) == ["SKILL.md", "agents", "rationale-template.md", "resolve-open-questions.md", "simple-design.md"]
    assert sorted(p.name for p in (ARCHITECT / "agents").iterdir()) == ["sketch.md"]
    assert not DESIGN.joinpath("references/runner-prompt.md").exists()
    for internal in ("design/playbooks/", "design/references/", "route `sketch`"):
        assert internal not in skill
    assert "route `spec`" not in skill
    assert "arena" not in skill.lower() and "**why**" not in skill and "`why`" not in skill


def test_simple_design_runs_inline_without_full_flow_workers():
    skill = (ARCHITECT / "SKILL.md").read_text()
    simple = (ARCHITECT / "simple-design.md").read_text()

    assert "[Simple design](simple-design.md)" in phase(skill, "## Fast path")
    assert "complete A–C there and proceed to Phase D" in skill
    assert "Full flow only. *Use `subagents` skill" in phase(skill, "## Phase B")
    assert "[Sketch prompt](agents/sketch.md)" in simple
    assert "Perform A–C inline" in simple
    assert "Skip Fill design gaps and Resolve open questions" in simple
    assert "No subagents, `challenge` or checkpoint" in simple
    assert "Phase E trigger → full flow" in simple


def test_ground_sharpens_then_how_investigates_docs_and_code():
    skill = (ARCHITECT / "SKILL.md").read_text()
    ground = phase(skill, "## Phase A")

    assert ground.index("`sharpen` skill: sharpen the user request") < ground.index("`research`")
    assert "glossary" in ground and "ubiquitous language" in ground
    assert "`research` skill: route `how`" in ground and "`quick` depth" in ground
    assert "return cited findings inline" in ground
    assert "Spawn the registered" not in ground
    assert "repository/docs root" in ground and "touched paths" in ground
    assert "documentation, code patterns, constraints, dependencies and unknowns" in ground
    assert "Blocked lookup → record the gap" in ground
    assert "`how` as in Phase A" in phase(skill, "## Phase E")
    assert "attention points" in phase(skill, "## Phase B")
    resolve = (ARCHITECT / "resolve-open-questions.md").read_text()
    assert "route `how`, `quick` depth, inline evidence" in resolve
    assert "`thorough`" not in resolve
    assert not (ARCHITECT / "agents/librarian.md").exists()


def test_sketch_is_one_brainy_call_with_model_from_subagents_only():
    skill = (ARCHITECT / "SKILL.md").read_text()
    brainy = (ARCHITECT / "agents/sketch.md").read_text()
    rationale = (ARCHITECT / "rationale-template.md").read_text()
    sketch = phase(skill, "## Phase B")

    assert "exactly one `brainy` agent" in sketch
    assert "select `reasoner` profile for `brainy`" in sketch
    assert "How findings and evidence links" in sketch
    assert "at most twice" in sketch
    assert brainy.count("`practices` skill") == 1
    assert "`principles` skill" not in brainy
    assert "architecture profiles and language conventions" in brainy
    assert "`Incremental evolution`" in brainy
    assert "Never spawn subagents" in brainy
    for requirement in (
        "types, classes, method and function signatures",
        "`not implemented` bodies",
        "module boundaries",
        "Caller's usage first",
        "`// TODO` pseudocode",
        "module-map.md",
        "rationale.md",
    ):
        assert requirement in brainy
    combined = "\n".join((skill, brainy, rationale))
    assert "Generate exactly one complete whole-shape design" in skill
    assert "Generate exactly one complete whole-shape design" in brainy
    for removed in (
        "at least two",
        "Design it twice",
        "## Alternatives considered",
        "Do not draft, compare, or retain alternatives",
    ):
        assert removed not in combined, removed


def test_sketch_screens_one_candidate_before_synthesis_without_execution():
    skill = (ARCHITECT / "SKILL.md").read_text()
    brainy = (ARCHITECT / "agents/sketch.md").read_text()
    sketch = phase(skill, "## Phase B")

    for principle in ("Incremental evolution", "Reuse before reinventing", "Module design"):
        assert f"`{principle}`" in sketch and f"`{principle}`" in brainy
    assert "`practices` skill" in sketch
    assert "before writing the Synthesis decision" in brainy
    assert "Do not invoke Challenge or run code in Phase B" in sketch
    assert "`challenge` skill" not in sketch
    assert "every gap is fixed or recorded in `rationale.md`" in sketch
    assert "opposite model family to the first `brainy`" in sketch
    assert "never fill gaps inline" in sketch
    assert "Complete this before Phase C, even with a checkpoint" in sketch
    assert "Never start Phase D, hand off, freeze a task graph" in phase(skill, "## Phase C")


def test_open_questions_resolved_without_ask_user_tool():
    skill = (ARCHITECT / "SKILL.md").read_text()
    resolve = (ARCHITECT / "resolve-open-questions.md").read_text()

    assert "Run identically in both modes, before any human answer" in resolve
    questions = phase(skill, "## Questions")
    assert "Every phase and mode: **MUST NOT** use question or input tools" in questions
    assert "❓ **Q1**" in questions
    assert "print a question batch and wait for the human" in resolve
    assert "SKILL.md" not in resolve
    assert "mark the best one `(recommended)`" in resolve
    assert "Take each `(recommended)` option" in resolve
    assert "Hard-to-reverse choices" in resolve
    assert "Autonomous mode: no such choice → proceed" in resolve
    assert "[Resolve open questions](resolve-open-questions.md)" in phase(skill, "## Phase C")


def test_agree_is_opt_in():
    skill = (ARCHITECT / "SKILL.md").read_text()
    agree = phase(skill, "## Phase C")

    assert "Default: proceed directly to implementation" in agree
    assert "`design` skill" not in skill
    assert "design-only" not in skill
    implement = phase(skill, "## Phase D")
    assert "architecture profiles and language conventions" in implement and "`practices` skill" in implement


def test_factory_uses_one_autonomous_feature_flow_and_optional_checkpoint():
    playbook = (FACTORY / "playbooks/feature.md").read_text()
    skill = (FACTORY / "SKILL.md").read_text()
    help_text = (FACTORY / "help.md").read_text()

    assert "## Interactive" not in playbook
    assert "## Auto" not in playbook
    assert "Select mode" not in playbook
    assert "arena" not in playbook.lower()
    assert "screens one candidate for design gaps" in playbook
    assert "Challenge result" not in playbook
    assert "design-only" not in playbook
    assert "Run `design` skill: route `spec`" in playbook
    assert 'research the affected subsystem' not in playbook
    assert 'use `spec` mode' not in playbook
    assert playbook.index('`sketch` skill') < playbook.index('`swarm` skill')
    assert 'show absolute artifact paths after screening and before the checkpoint' in playbook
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
