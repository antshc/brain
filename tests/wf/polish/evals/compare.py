"""Prepare, run and compare isolated Polish evaluations on demand."""

from __future__ import annotations

import argparse
from difflib import unified_diff
from hashlib import sha256
import json
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
SKILL = Path("plugins/wf/skills/polish")
LEGACY_NAME = "co-author"
BASELINE = "709e10d5101a447084a4a26f0357a4d486605cac"
VARIANTS = ("baseline", "candidate")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def manifest(directory):
    return {
        p.relative_to(directory).as_posix(): sha256(p.read_bytes()).hexdigest()
        for p in sorted(directory.rglob("*"))
        if p.is_file()
    }


def prepare(output, baseline):
    revision = git("rev-parse", "--verify", f"{baseline}^{{commit}}").decode().strip()
    for source in (SKILL, SKILL.with_name(LEGACY_NAME)):
        files = git("ls-tree", "-r", "--name-only", "-z", revision, "--", source.as_posix())
        if files:
            break
    else:
        raise ValueError(f"No {SKILL.name} skill at {revision}")
    output.mkdir(parents=True)
    for variant in VARIANTS:
        (output / variant / "outputs").mkdir(parents=True)
    baseline_skill = output / "baseline" / source.name
    for name in files.decode().rstrip("\0").split("\0"):
        path = baseline_skill / Path(name).relative_to(source)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(git("show", f"{revision}:{name}"))
    candidate = output / "candidate" / SKILL.name
    shutil.copytree(ROOT / SKILL, candidate)
    shutil.copyfile(HERE / "cases.json", output / "cases.json")
    write_json(output / "manifest.json", {
        "baseline_commit": revision,
        "candidate_head": git("rev-parse", "HEAD").decode().strip(),
        "cases_sha256": sha256((output / "cases.json").read_bytes()).hexdigest(),
        "baseline_files": manifest(baseline_skill),
        "candidate_files": manifest(candidate),
    })


def snapshot(output: Path, variant: str) -> Path:
    for name in (SKILL.name, LEGACY_NAME):
        skill = output / variant / name
        if (skill / "SKILL.md").is_file():
            return skill
    raise ValueError(f"No skill snapshot in {output / variant}")


def validate_record(record):
    if not isinstance(record, dict) or not isinstance(record.get("output"), str):
        raise ValueError("Adapter must return a JSON object with the actual 'output' string")
    if record.get("route") is not None and not isinstance(record["route"], str):
        raise ValueError("Adapter route must be a string or null")
    for key in ("reads", "writes"):
        values = record.get(key)
        if values is not None and (
            not isinstance(values, list) or not all(isinstance(value, str) for value in values)
        ):
            raise ValueError(f"Adapter {key} must be a list of strings or null")


def run(output, command):
    cases = read_json(output / "cases.json")["cases"]
    for case in cases:
        for variant in VARIANTS:
            dest = output / variant / "outputs" / f"{case['id']}.json"
            if dest.exists():
                continue
            # Copy for every case so model side effects cannot leak to the next arm or case.
            skill = snapshot(output, variant)
            prompt = case["prompt"].replace("{{skillName}}", skill.name)
            with tempfile.TemporaryDirectory(prefix="polish-eval-") as directory:
                workspace = Path(directory)
                shutil.copytree(skill, workspace / skill.name)
                for name, content in case.get("files", {}).items():
                    path = workspace / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(content, encoding="utf-8")
                before = manifest(workspace)
                completed = subprocess.run(
                    command, cwd=workspace, input=prompt, text=True, capture_output=True,
                    check=False, timeout=600,
                )
                if completed.stderr:
                    dest.with_suffix(".log").write_text(completed.stderr, encoding="utf-8")
                if completed.returncode:
                    raise ValueError(f"{variant}/{case['id']}: adapter exited {completed.returncode}")
                after = manifest(workspace)
                record = json.loads(completed.stdout)
                validate_record(record)
                actual_writes = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
                if record.get("writes") is not None:
                    record["writes"] = sorted(set(record["writes"]) | set(actual_writes))
                write_json(dest, record)


def assess(case, record, variant):
    failures = []
    missing = []
    if "route" not in record:
        missing.append("route trace")
    elif record["route"] != case["route"]:
        failures.append(f"route {record['route']!r}, expected {case['route']!r}")
    if record.get("writes") is None:
        missing.append("writes trace")
    elif record["writes"]:
        failures.append(f"unexpected writes: {', '.join(record['writes'])}")
    for value in case.get("required", []):
        if value not in record["output"]:
            failures.append(f"missing literal {value!r}")
    for value in case.get("forbidden", []):
        if value in record["output"]:
            failures.append(f"unexpected literal {value!r}")
    reads = record.get("reads")
    if reads is None:
        missing.append("read trace")
    else:
        for name in case.get("read_checks", {}).get(variant, []):
            if name not in reads:
                failures.append(f"required resource not read: {name}")
        for name in case.get("skip_checks", {}).get(variant, []):
            if name in reads:
                failures.append(f"unexpected resource read: {name}")
    return failures, missing


def read_bytes(output, variant, reads):
    if reads is None:
        return "unknown"
    skill = snapshot(output, variant)
    resources = {(skill / name).resolve() for name in reads}
    return str(sum(path.stat().st_size for path in resources if path.is_relative_to(skill) and path.is_file()))


def compare(output):
    cases = read_json(output / "cases.json")["cases"]
    blind = output / "blind"
    blind.mkdir(exist_ok=True)
    mapping_path = output / "blind-key.json"
    if mapping_path.exists():
        mapping = read_json(mapping_path)
    else:
        rng = random.SystemRandom()
        mapping = {case["id"]: rng.sample(VARIANTS, k=2) for case in cases}
        write_json(mapping_path, mapping)
    report = ["# Polish comparison", "", "Check the blind copies first. Use the review criteria in the eval README.", ""]
    blind_index = ["# Blind review", "", "Score each pair on fidelity, clarity, and concision before opening the labeled comparison.", ""]
    complete = True
    for case in cases:
        key = case["id"]
        report.extend([f"## {key}", ""])
        records = {}
        for variant in VARIANTS:
            record_path = output / variant / "outputs" / f"{key}.json"
            if not record_path.exists():
                report.append(f"- {variant}: missing output.")
                complete = False
                continue
            record = read_json(record_path)
            validate_record(record)
            records[variant] = record
            md = record_path.with_suffix(".md")
            md.write_text(record["output"], encoding="utf-8")
            failures, missing = assess(case, record, variant)
            result = "Failures: " + "; ".join(failures) if failures else "Literal checks passed"
            if missing:
                result += "; unverified: " + ", ".join(missing)
            report.append(f"- [{variant}]({md.relative_to(output).as_posix()}): {result}. "
                          f"Output {len(record['output'].encode())} B. "
                          f"Unique skill resources read {read_bytes(output, variant, record.get('reads'))} B.")
        report.extend(f"- Review: {item}" for item in case["review"])
        if len(records) == 2:
            paths = []
            for label, variant in zip(("A", "B"), mapping[key], strict=True):
                path = blind / f"{key}-{label}.md"
                path.write_text(records[variant]["output"], encoding="utf-8")
                paths.append(f"[{label}]({path.name})")
            blind_index.append(f"- {key}: {' · '.join(paths)}")
            diff = "".join(unified_diff(
                records["baseline"]["output"].splitlines(keepends=True),
                records["candidate"]["output"].splitlines(keepends=True),
                fromfile="baseline", tofile="candidate",
            ))
            diff_path = output / f"{key}.diff"
            diff_path.write_text(diff, encoding="utf-8")
            report.extend([
                f"- [Full diff]({diff_path.name})",
                "",
                "|Baseline excerpt|Candidate excerpt|",
                "|---|---|",
                "| " + " | ".join(
                    " ".join(records[variant]["output"].split())[:240]
                    .replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")
                    for variant in VARIANTS
                ) + " |",
            ])
        report.append("")
    (blind / "index.md").write_text("\n".join(blind_index) + "\n", encoding="utf-8")
    (output / "comparison.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    return complete


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("output", type=Path)
    prep.add_argument("--baseline", default=BASELINE)
    execute = commands.add_parser("run")
    execute.add_argument("output", type=Path)
    execute.add_argument("adapter", nargs=argparse.REMAINDER)
    report = commands.add_parser("compare")
    report.add_argument("output", type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    try:
        if args.action == "prepare":
            prepare(output, args.baseline)
        elif args.action == "run":
            if not args.adapter:
                parser.error("run requires an adapter command")
            run(output, args.adapter)
        elif not compare(output):
            return 1
    except (OSError, ValueError, subprocess.SubprocessError) as exception:
        print(f"polish eval: {exception}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
