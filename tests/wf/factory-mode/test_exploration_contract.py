from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
FACTORY = REPO / "plugins/wf/install/assets/factory-mode"
TESTING = REPO / "plugins/wf/install/assets/testing/SKILL.md"
SKILLS = REPO / "plugins/wf/skills"


def read(path: Path) -> str:
    return path.read_text()


def test_review_skill_owns_explore_route():
    skill = read(SKILLS / "review/SKILL.md")
    row = next(r for r in skill.splitlines() if r.startswith("| `explore` |"))
    assert "(playbooks/explore.md)" in row
    playbook = read(SKILLS / "review/playbooks/explore.md")
    for required in ("`REQUIREMENTS`", "`derived`", "API first", "UI-only", "route `Select`",
                     "`runtime` skill", "`challenge-this` skill", "route `Explore`",
                     "no production edits", "never posts"):
        assert required in playbook
    for required in ("tmp/exploratory-testing/", "<task-slug>-<run-id>",
                     "@outputPath=<destination>/charters/",
                     "FIX REQUIRED", "NO VERIFIED DEFECTS", "INCOMPLETE",
                     "review-comment suspicion", "relative links"):
        assert required in playbook


def test_factory_mode_uses_review_explore_in_both_routes():
    assert not (FACTORY / "references/exploratory-testing.md").exists()
    auto = read(FACTORY / "references/automated-review.md")
    assert "using route `explore`" in auto
    review = read(FACTORY / "playbooks/review.md")
    assert "Automated review **Explore changed behavior**" in review
    assert review.index("**Prove once with `challenge-this`.**") < review.index("**Explore.**")
    assert "Explore changed behavior" in read(FACTORY / "playbooks/feature.md")


def test_caller_supplies_method_skills_to_challenge_this():
    testing = read(TESTING)
    assert "| Explore |" in testing
    assert "\n## Explore\n" in testing
    skill = read(SKILLS / "challenge-this/SKILL.md")
    assert "method skills" in skill
    assert "route `Explore`" not in skill
    assert "route `Explore`" in read(SKILLS / "review/playbooks/explore.md")


def test_review_code_returns_requirements_for_callers():
    assert "Return `REQUIREMENTS`" in read(SKILLS / "review/playbooks/code.md")


def test_runtime_is_installable_and_repo_agnostic():
    runtime = REPO / "plugins/wf/install/assets/runtime/SKILL.md"
    text = read(runtime)
    assert text.startswith("---\nname: runtime\n")
    for required in ("## Discover (always first)", "## Feature maps", "Mode: Exploratory", "## Completion criteria"):
        assert required in text
    for repo_specific in ("zic", "keycloak", "zappliance", "aws-mock"):
        assert repo_specific not in text.lower()
    assert "assets/runtime/SKILL.md" in read(REPO / "plugins/wf/install/install.md")
    assert "Mode: Exploratory" in read(TESTING)
