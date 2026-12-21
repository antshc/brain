from pathlib import Path

SKILLS = Path(__file__).resolve().parents[3] / "plugins/wf/skills"
ROOT = SKILLS / "wayfinder"
ENTRY = (ROOT / "SKILL.md").read_text()
HLD = (ROOT / "references/hld.md").read_text()
RESEARCH = (ROOT / "references/research.md").read_text()
TOPICS = (ROOT / "references/topic-types.md").read_text()


def test_standalone_modes_and_resume():
    assert "name: wayfinder" in ENTRY
    assert "references/hld.md" in ENTRY and "references/research.md" in ENTRY
    assert "exactly one mode reference" in ENTRY
    assert "Mode: <hld | research>" in ENTRY
    assert "conflicting explicit mode" in ENTRY
    for skill in ("design", "research"):
        assert not (SKILLS / skill / "wayfinder").exists()
        assert "| `wayfinder` |" not in (SKILLS / skill / "SKILL.md").read_text()
    assert not (SKILLS / "design/playbooks/wayfinder.md").exists()


def test_modes_share_discovery_with_hld_only_contract_design():
    assert "`design` skill" in HLD and "route `hld`" in HLD
    assert "`polish` skill: route `research`" in RESEARCH
    assert "Both modes share discovery; HLD additionally supports Contract design" in ENTRY
    assert "`design` skill: resolve decisions through Grill" in ENTRY
    for mode in (HLD, RESEARCH):
        assert "## Interview" not in mode
        assert "## Additional topic types" not in mode
        assert "Small effort:" not in mode
    for topic in ("Research", "Experiment", "Decision", "Task"):
        assert f"| {topic} |" in TOPICS
    for label in ("research", "experiment", "grilling", "task"):
        assert f"`wayfinder:{label}`" in TOPICS
        assert f"`wayfinder:{label}`" not in ENTRY
    assert "`wayfinder:contract-design`" in HLD
    assert "`wayfinder:contract-design`" not in ENTRY + TOPICS + RESEARCH
    assert "Before proposing, classifying or resuming topics, read [Topic types](references/topic-types.md) in full" in ENTRY
    assert "Read [Living document](references/living-document.md) in full and reconcile" in ENTRY
    assert "## Contract design" in HLD and "## Contract selection" in HLD
    assert "## Contract design" not in RESEARCH + TOPICS
    assert "`principles` skill" not in ENTRY
    assert "Artifact locations" in RESEARCH and "Artifact locations" in HLD
    assert not list(ROOT.rglob("*.template.md"))
    assert "Code Sketch" not in ENTRY + TOPICS + HLD


def test_wayfinder_gates_ticket_creation_and_runs_helpers_without_nesting():
    wayfinder = ENTRY
    approval = wayfinder.split("## Work item approval", 1)[1].split("\n## ", 1)[0]
    execution = wayfinder.split("## Helper execution", 1)[1].split("\n## ", 1)[0]

    assert "- Work item approval" in wayfinder
    assert "before creating the map or any map child or sub-issue and before dispatching Research" in approval
    assert "- **Create the map**: only after Work item approval." in wayfinder
    assert "- **Create a topic**: only after Work item approval." in wayfinder
    assert "- **Create a sub-issue**: only after Work item approval." in wayfinder
    assert "**MUST NOT** wrap a helper in a subagent." in execution
    assert "Interview phases" in execution
    for helper in ("Research", "Prototype", "Human interview"):
        assert f"| {helper} |" in execution
    assert "`prove` skill" not in execution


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


def test_wayfinder_uses_existing_prototype_routes_for_risk_experiments():
    prototype = (SKILLS / "prototype/SKILL.md").read_text()
    integration = (SKILLS / "github/references/wayfinder.md").read_text()
    assert "For risk experiments, select a suitable Prototype route" in ENTRY
    assert "no suitable runnable route" in ENTRY
    assert "verificationMethod=prototype" in ENTRY
    assert "Research and evidence-only prototype results integrate automatically" in ENTRY
    assert "Research and evidence-only Prototype results integrate automatically" in integration
    for route in ("logic", "code", "ui", "cloud"):
        assert f"| `{route}` |" in prototype
        assert (SKILLS / f"prototype/playbooks/{route}.md").is_file()
    assert "| `verify` |" not in prototype
    assert "playbooks/verify.md" not in prototype
    assert not (SKILLS / "prototype/playbooks/verify.md").exists()
    assert "`challenge` skill" not in ENTRY + TOPICS + HLD + RESEARCH
    assert "Challenge" not in integration

def test_inline_approval_precedes_map_creation_and_document_setup():
    approval = ENTRY.split("## Work item approval", 1)[1].split("\n## ", 1)[0]
    setup = ENTRY.split("## Session and document", 1)[1].split("\n## ", 1)[0]
    tracker = (SKILLS / "github/references/wayfinder.md").read_text()
    assert "Present the map and proposed topics inline" in approval
    assert "No proposal files" in approval
    assert "approval identity" in approval and "reapprove" in approval
    assert "tmp/wayfinder" not in ENTRY and "sandbox:" not in approval
    assert setup.index("Create the map") < setup.index("resolve the initiative ID") < setup.index("Prepare a document worktree")
    assert "before topic evidence dispatch" in setup
    assert "No proposal review files" in tracker


def test_new_maps_use_one_flat_type_first_artifact_directory():
    assert "docs/ongoing/<initiative-id>-<initiative-slug>/" in ENTRY
    for name in (
        "hld-<initiative-id>-<initiative-slug>.md",
        "research-<initiative-id>-<initiative-slug>.md",
        "research-<topic-id>-<topic-slug>.md",
        "prototype-<topic-id>-<topic-slug>/",
        "prototype-<topic-id>-<topic-slug>-verify/",
        "prototype-root-verify/",
    ):
        assert name in ENTRY
    assert "Existing maps retain verified paths" in ENTRY
    for document in (ENTRY, HLD, RESEARCH, TOPICS):
        assert "docs/research/<initiative-slug>" not in document
        assert "docs/prototype/<initiative-slug>" not in document


def test_candidate_prototype_approval_is_disclosed_on_demand():
    approval = (ROOT / "references/prototype-approval.md").read_text()
    assert "[Prototype approval](references/prototype-approval.md)" in ENTRY
    assert "awaiting approval" in approval
    assert "Require explicit approval of current payload" in approval
    assert "Require explicit approval of current payload" not in ENTRY
