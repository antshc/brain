from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
FACTORY = REPO / "plugins/wf/install/assets/factory-mode"
TESTING = REPO / "plugins/wf/install/assets/testing/SKILL.md"
SKILLS = REPO / "plugins/wf/skills"
EXPLORATORY = SKILLS / "exploratory-testing"


def read(path: Path) -> str:
    return path.read_text()


def test_exploratory_testing_owns_orchestration_and_charter_execution():
    skill = read(EXPLORATORY / "SKILL.md")
    assert skill.startswith("---\nname: exploratory-testing\n")
    for required in ("user request", "user story", "feature maps", "`derived`",
                     "tmp/exploratory-testing/", "`challenge` skill",
                     "route `charter`", "FIX REQUIRED",
                     "INCOMPLETE", "relative links"):
        assert required in skill
    charter = read(EXPLORATORY / "references/charter.md")
    for required in ("GUI for UI-only", "`testing` skill", "`runtime` skill",
                     "Cloud Safety", "No production edits or commits",
                     "stop rule", "replay commands"):
        assert required in charter
    assert "/exploratory-testing" in read(EXPLORATORY / "README.md")


def test_exploratory_testing_consolidates_parallel_charters_into_one_report():
    skill = read(EXPLORATORY / "SKILL.md")
    assert "Orchestrator alone writes `<destination>/explore.md`" in skill
    assert "omit `@outputPath`" in skill
    assert "`<destination>/evidence/iteration-<n>/`" in skill
    assert "Case,Expected,Actual,Verdict" in skill
    assert "No global pass/fail verdict" in skill
    assert "discovery.md" not in skill
    assert "<destination>/charters/" not in skill
    readme = read(EXPLORATORY / "README.md")
    assert "| Case | Expected | Actual | Verdict |" in readme
    assert "## X-1" in readme and "## X-2" in readme


def test_exploratory_testing_supports_iterative_risk_followup():
    skill = read(EXPLORATORY / "SKILL.md")
    assert "First iteration: broad, shallow exploration" in skill
    assert "read the previous report" in skill
    assert "selected risk/anomaly IDs" in skill
    assert "One iteration per invocation" in skill
    assert "Reuse report and stable IDs" in skill
    assert "Risks and anomalies" in skill
    assert "`R-<n>`" in skill and "`A-<n>`" in skill
    assert "observed anomalies, unexercised risks" in read(EXPLORATORY / "references/charter.md")
    assert "investigate A-1 and R-2" in read(EXPLORATORY / "README.md")


def test_review_and_testing_no_longer_own_exploration_routes():
    assert not (SKILLS / "review/playbooks/explore.md").exists()
    assert "| `explore` |" not in read(SKILLS / "review/SKILL.md")
    testing = read(TESTING)
    assert "| Explore |" not in testing
    assert "\n## Explore\n" not in testing


def test_factory_mode_delegates_to_exploratory_testing_in_both_routes():
    auto = read(FACTORY / "references/automated-review.md")
    assert "Use `exploratory-testing` skill" in auto
    assert "Charters" not in auto
    review = read(FACTORY / "playbooks/review.md")
    handoff = "**Exploratory testing handoff**"
    assert handoff in review
    assert review.index("**Prove once with `challenge`.**") < review.index(handoff)
    assert handoff in read(FACTORY / "playbooks/feature.md")


def test_challenge_accepts_caller_method_skills():
    skill = read(SKILLS / "challenge/SKILL.md")
    assert "method skills" in skill
    assert "route `Explore`" not in skill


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
    assert "Mode: Exploratory" in read(EXPLORATORY / "references/charter.md")
