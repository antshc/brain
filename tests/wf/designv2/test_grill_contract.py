from pathlib import Path

import yaml


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / "plugins" / "wf" / "skills"
DESIGN_V2 = SKILLS / "designv2"


def test_explicit_entry_point_and_local_wayfinder_handoffs():
    entry = (DESIGN_V2 / "SKILL.md").read_text()
    metadata = yaml.safe_load(entry.split("---", 2)[1])
    assert metadata["name"] == "designv2"
    assert metadata["disable-model-invocation"] is True
    assert "[Grill](playbooks/grill.md)" in entry
    assert "[Wayfinder](playbooks/wayfinder.md)" in entry

    baseline_grill = (SKILLS / "design/playbooks/grill.md").read_text()
    assert "Spawn the `how` agent" in baseline_grill
    wayfinder = (DESIGN_V2 / "playbooks/wayfinder.md").read_text()
    assert "Read the Grill playbook registered in the router" in wayfinder
    assert "Grill calls Research for facts" in wayfinder
    grill = (DESIGN_V2 / "playbooks/grill.md").read_text()
    assert "[HLD playbook](./hld.md)" in grill


def test_grill_calls_research_and_research_owns_fact_routing():
    grill = (DESIGN_V2 / "playbooks/grill.md").read_text()
    lookup = next(line for line in grill.splitlines() if line.startswith("| Fact lookup |"))
    assert "Use `research` skill" in lookup
    assert "cited report" in lookup
    assert "Research selects the route" in lookup
    assert "checkout/ref" in lookup
    assert "Read each returned report in full" in lookup
    assert "Spawn the `how` agent" not in grill
    assert "via Why" not in grill
    assert "via Web" not in grill


def test_librarian_scans_scope_and_keeps_partial_coverage_visible():
    grill = (DESIGN_V2 / "playbooks/grill.md").read_text()
    librarian = (DESIGN_V2 / "agents/librarian.md").read_text()
    assert "initial scope" in grill and "when the touched surface grows" in grill
    assert "previously unmatched rows" in librarian
    assert "`DEPLOYMENT.md` when present" in librarian
    assert "Missing optional docs are normal" in librarian
    assert "Use `architecture-records` skill" in librarian
    assert "Never count an incomplete read as coverage" in librarian
    assert "successfully read document sections or bodies" in librarian

    closing = (DESIGN_V2 / "references/closing-sweep.md").read_text()
    assert "missing or stale row inventory through Document discovery" in closing
    assert "Report incomplete index coverage" in closing


def test_ledger_resumes_only_designv2_state_and_deduplicates_reads():
    ledger = (DESIGN_V2 / "references/track-ledger.md").read_text()
    assert "designv2-ledger.md" in ledger
    assert "Require `Workflow: designv2` and the same session ID, repository, and interview topic" in ledger
    assert "Upsert one entry per checkout and repo-relative path" in ledger
    assert "Preserve confirmed body-read history across rescans and resume" in ledger
    assert "`Opened documents`, `Index coverage`" in ledger
    assert "report link when available" in ledger
