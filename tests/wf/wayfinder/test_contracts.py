from pathlib import Path

SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
ROOT = SKILLS / "wayfinder"
ENTRY = (ROOT / "SKILL.md").read_text()
HLD = (ROOT / "references/hld.md").read_text()
RESEARCH = (ROOT / "references/research.md").read_text()
TRACKER = (SKILLS / "github/references/wayfinder.md").read_text()


def section(text: str, heading: str) -> str:
    return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]


def test_standalone_modes_and_resume():
    assert "name: wayfinder" in ENTRY
    assert "references/hld.md" in ENTRY and "references/research.md" in ENTRY
    assert "exactly one mode reference" in ENTRY
    assert "map URL or number" in ENTRY
    assert "conflicting mode" in ENTRY
    for skill in ("design", "research"):
        assert not (SKILLS / skill / "wayfinder").exists()
        assert "| `wayfinder` |" not in (SKILLS / skill / "SKILL.md").read_text()
    assert not (SKILLS / "design/playbooks/wayfinder.md").exists()


def test_modes_share_discovery_with_hld_only_deep_module_design():
    assert "`design` skill" in HLD and "route `hld`" in HLD
    assert "`polish` skill: route `research`" in RESEARCH
    topics = section(ENTRY, "Ticket types")
    for topic, label, mode in (
        ("Research", "research", "AFK"),
        ("Prototype", "prototype", "AFK"),
        ("Grilling", "grilling", "HITL"),
        ("Task", "task", "AFK/HITL"),
        ("Deep module design", "deep-module-design", "AFK"),
    ):
        assert f"| {topic} | `wayfinder:{label}` | {mode} |" in topics
    assert "HLD only" in topics
    assert "## Deep module design" in HLD and "## Deep module design" not in RESEARCH


def test_worktree_and_review_map_precede_publication():
    chart = section(ENTRY, "Chart the map")
    assert chart.index("Small effort") < chart.index("Create the Wayfinder worktree")
    assert chart.index("Create the Wayfinder worktree") < chart.index("map.md")
    assert chart.index("map.md") < chart.index("explicit approval")
    assert chart.index("explicit approval") < chart.index("Publish the GitHub map")
    assert chart.index("Publish the GitHub map") < chart.index("living document")
    assert "GitHub map is canonical" in ENTRY
    assert "wayfinder:map" in ENTRY
    assert "No GitHub writes before approval" in chart
    assert "native sub-issues" in ENTRY


def test_afk_evidence_has_separate_prs_and_manual_merge():
    integration = (ROOT / "references/integration.md").read_text()
    assert "`subagents` skill" in ENTRY and "parallel" in ENTRY
    for prefix in ("research/<topic-slug>", "prototype/<topic-slug>"):
        assert prefix in ENTRY
    for behavior in ("commit", "push", "PR", "checks", "worktree"):
        assert behavior in integration
    assert "Only the user merges PRs" in ENTRY
    assert "Only the user merges PRs" in TRACKER
    assert "merged PR" in integration
    assert "independent" in ENTRY and "prerequisite" in ENTRY
    assert "prototype-approval.md" not in ENTRY
    assert not (ROOT / "references/prototype-approval.md").exists()
    assert not (ROOT / "references/topic-types.md").exists()
    assert not (ROOT / "references/living-document.md").exists()


def test_deep_module_options_are_autonomous_and_share_one_branch():
    assert "one branch and worktree" in HLD
    assert "one PR" in HLD
    assert "3+" in HLD
    assert "recommendation" in HLD
    assert "no human choice gate" in HLD
    assert "selected-only" not in HLD + TRACKER


def test_dependency_direction_is_one_way():
    assert "`research` skill" in ENTRY
    assert "`design` skill" in HLD
    for skill in ("design", "research"):
        for path in (SKILLS / skill).rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            assert "wayfinder" not in path.relative_to(SKILLS / skill).as_posix().lower(), path
            assert b"wayfinder" not in path.read_bytes().lower(), path


def test_design_handoff_uses_generic_caller_contracts():
    grill = (SKILLS / "design/playbooks/grill.md").read_text()
    hld = (SKILLS / "design/playbooks/hld.md").read_text()
    assert "Honor the supplied interview scope and phase boundaries." in grill
    assert "return confirmed answers, remaining questions and ledger state" in grill
    assert "If the caller explicitly owns risk verification" in hld
    assert "The caller owns integration, commits and synchronization" in hld
    assert "retain risk verification, dispatch and integration ownership" in HLD


def test_risk_investigation_uses_existing_prototype_routes():
    prototype = (SKILLS / "prototype/SKILL.md").read_text()
    integration = (ROOT / "references/integration.md").read_text()
    assert "risk" in ENTRY and "root" in ENTRY
    assert "no suitable runnable route" in integration
    for route, playbook in (("logic", "logic"), ("code", "deep-module"), ("ui", "ui"), ("cloud", "cloud")):
        assert f"| `{route}` |" in prototype
        assert (SKILLS / f"prototype/playbooks/{playbook}.md").is_file()
    assert not (SKILLS / "prototype/playbooks/code.md").exists()
    assert not (SKILLS / "prototype/playbooks/verify.md").exists()
    assert "`challenge` skill" not in ENTRY + HLD + RESEARCH


def test_new_maps_use_one_flat_type_first_artifact_directory():
    assert "docs/ongoing/<initiative-id>-<initiative-slug>/" in ENTRY
    for name in (
        "hld-<initiative-id>-<initiative-slug>.md",
        "research-<initiative-id>-<initiative-slug>.md",
        "research-<topic-id>-<topic-slug>.md",
        "prototype-<topic-id>-<topic-slug>/",
        "map.md",
    ):
        assert name in ENTRY
    assert "Existing maps retain verified paths" in ENTRY


def test_references_are_disclosed_directly():
    assert "## Contents" not in ENTRY
    refs = {path.name for path in (ROOT / "references").glob("*.md")}
    assert refs == {"hld.md", "research.md", "integration.md"}
    for ref in refs:
        assert f"references/{ref}" in ENTRY
