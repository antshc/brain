from __future__ import annotations

import json
from pathlib import Path

import pytest

from github_cli import cli, implement_spec as spec_gh


SPEC = "acme/specs#1"
A, B, C = (f"acme/shop#{number}" for number in (2, 3, 4))


def graph() -> dict:
    return {
        "spec": {"ref": SPEC}, "problems": [],
        "tickets": [
            {"ref": ref, "state": "open", "state_reason": None, "hitl": False, "blocked_by": []}
            for ref in (A, B, C)
        ],
    }


def plan(order=(A, B, C)) -> dict:
    return {"status": "completed", "result": {
        "specRef": SPEC, "stackOrder": list(order), "tickets": [{"ref": ref} for ref in (A, B, C)],
    }}


def paths(tmp_path: Path, native: dict, planner: dict) -> list[str]:
    for name, value in (("graph.json", native), ("planner.json", planner)):
        (tmp_path / name).write_text(json.dumps(value), encoding="utf-8")
    return ["stack", "next", "--graph", str(tmp_path / "graph.json"),
            "--planner", str(tmp_path / "planner.json"), "--out", str(tmp_path / "stack.json")]


def test_next_walks_the_order_as_tasks_complete_and_inputs_stay_unchanged(tmp_path, capsys):
    args = paths(tmp_path, graph(), plan())
    before = [(tmp_path / name).read_bytes() for name in ("graph.json", "planner.json")]
    for done, expected in (([], A), ([A], B), ([A, B], C), ([A, B, C], None)):
        assert cli.main(args + (["--done", *done] if done else [])) == 0
        result = json.loads(capsys.readouterr().out)
        assert result["next"] == expected and result["done"] == done and result["stop"] is None
        assert json.loads((tmp_path / "stack.json").read_text())["next"] == expected
    assert [(tmp_path / name).read_bytes() for name in ("graph.json", "planner.json")] == before


def test_done_outside_the_order_prefix_does_not_skip_a_layer():
    assert spec_gh.next_layer(graph(), [A, B, C], {B})["next"] == A


@pytest.mark.parametrize("change, done, reason", [
    ({"hitl": True}, {A, B}, "hitl"),
    ({"state": "closed", "state_reason": "completed"}, {A}, "unverified-closed"),
    ({"state": "closed", "state_reason": "not_planned"}, {A, B}, "closed-without-completion"),
])
def test_the_stack_stops_at_the_first_unreleasable_task(change, done, reason):
    native = graph()
    native["tickets"][1].update(change)
    result = spec_gh.next_layer(native, [A, B, C], done)
    assert result["next"] is None and result["stop"] == {"ref": B, "reason": reason}
    assert result["done"] == [A] and result["remaining"] == [B, C]


def test_external_blockers_need_verified_completion():
    native = graph()
    external = {"ref": "other/repo#9", "state": "closed", "state_reason": "completed", "hitl": False}
    native["tickets"][0]["blocked_by"] = [external]
    assert spec_gh.next_layer(native, [A, B, C], set())["stop"] == {"ref": A, "reason": "blocked-by:other/repo#9"}
    assert spec_gh.next_layer(native, [A, B, C], {external["ref"]})["next"] == A
    external["state_reason"] = "not_planned"
    assert spec_gh.next_layer(native, [A, B, C], {external["ref"]})["stop"]["reason"] == "blocked-by:other/repo#9"


def test_order_must_respect_native_blockers(tmp_path, capsys):
    native = graph()
    native["tickets"][0]["blocked_by"] = [{"ref": B, "state": "open", "state_reason": None}]
    args = paths(tmp_path, native, plan())
    assert cli.main(args) == 2
    assert "before its native blockers" in capsys.readouterr().err
    assert not (tmp_path / "stack.json").exists()


@pytest.mark.parametrize("mutation", [
    lambda p: p.update(status="failed"),
    lambda p: p["result"].update(specRef="other/specs#1"),
    lambda p: p["result"]["tickets"].pop(),
    lambda p: p["result"]["tickets"].append(p["result"]["tickets"][0]),
    lambda p: p["result"]["tickets"].append({"ref": "other/repo#8"}),
    lambda p: p["result"].update(stackOrder=[A, B]),
    lambda p: p["result"].update(stackOrder=[A, B, B, C]),
    lambda p: p["result"].pop("stackOrder"),
])
def test_invalid_planner_result_stops_before_writing(tmp_path, capsys, mutation):
    planner = plan()
    mutation(planner)
    assert cli.main(paths(tmp_path, graph(), planner)) == 2
    assert capsys.readouterr().err
    assert not (tmp_path / "stack.json").exists()


@pytest.mark.parametrize("target", ["graph.json", "planner.json"])
def test_output_cannot_overwrite_snapshot_or_planner(tmp_path, capsys, target):
    args = paths(tmp_path, graph(), plan())
    before = (tmp_path / target).read_bytes()
    args[-1] = str(tmp_path / target)
    assert cli.main(args) == 2
    assert "overwrite" in capsys.readouterr().err
    assert (tmp_path / target).read_bytes() == before
