from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import pytest
import yaml


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / 'plugins/wf/skills'
TESTING = REPO / 'plugins/wf/install/assets/testing'


def bundled_links(path: Path) -> Iterator[Path]:
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        parts = urlsplit(target)
        if not parts.scheme and parts.path.endswith('.md'):
            yield (path.parent / unquote(parts.path)).resolve()


@pytest.mark.parametrize('name', ['prove', 'challenge-this', 'prototype'])
def test_standalone_skill_resources_are_discoverable_and_local(name: str) -> None:
    root = SKILLS / name
    entry = root / 'SKILL.md'
    front = yaml.safe_load(entry.read_text().split('---', 2)[1])
    assert front['name'] == name
    assert not front.get('disable-model-invocation', False)
    assert len(front['description']) <= 300
    assert len(entry.read_text().splitlines()) < 300
    assert set(root.rglob('*.md')) - {entry} <= set(bundled_links(entry))
    for resource in root.rglob('*.md'):
        for target in bundled_links(resource):
            assert target.is_file(), (resource, target)
            assert target.is_relative_to(root), (resource, target)


def test_removed_entry_points_and_testing_kind_have_no_live_consumers() -> None:
    obsolete = ['experiment/SKILL.md', 'playbooks/prove.md',
                'playbooks/interrogate.md', 'playbooks/challenge-this.md',
                'interrogate/SKILL.md', 'kinds/experiment.md']
    assert not (SKILLS / 'experiment').exists()
    assert not (SKILLS / 'interrogate').exists()
    assert not (TESTING / 'kinds/experiment.md').exists()
    for path in list(SKILLS.rglob('*.md')) + list(TESTING.rglob('*.md')):
        content = path.read_text()
        assert not re.search(r'`experiment`\s+skill', content), path
        assert not any(target in content for target in obsolete), path


def test_execution_calls_are_one_way() -> None:
    integration = (SKILLS / 'prove/SKILL.md').read_text() + (SKILLS / 'prove/playbooks/existing-test.md').read_text()
    adversary = (SKILLS / 'challenge-this/adversary-prompt.md').read_text()
    assert re.search(r'Load and follow the `testing` skill[^\n]*using route `Select`', integration)
    assert re.search(r'Load and follow the `testing` skill[^\n]*using route `Run selected`', integration)
    assert 'Execute' not in adversary
    assert not re.search(r'Load and follow the `prove` skill', (SKILLS / 'challenge-this/SKILL.md').read_text())
    for resource in TESTING.rglob('*.md'):
        assert not re.search(r'\b(?:run|invoke|load|use)\s+`prove`\s+skill', resource.read_text(), re.I), resource
    assert not re.search(r'\b(?:run|invoke|load|use)\s+`challenge-this`\s+skill', (SKILLS / 'prove/SKILL.md').read_text(), re.I)
    for resource in (SKILLS / 'prove').rglob('*.md'):
        assert 'prototype' not in resource.read_text().lower(), resource


def test_testing_selection_and_execution_are_distinct_public_actions() -> None:
    entry = (TESTING / 'SKILL.md').read_text()
    headings = re.findall(r'^## (.+)$', entry, re.M)
    assert {'Select output', 'Run', 'Cloud Safety', 'Report'} <= set(headings)
    actions = entry.split('## Actions', 1)[1].split('## Discover', 1)[0]
    assert re.search(r'^\| Select \|', actions, re.M)
    assert re.search(r'^\| Run selected \|', actions, re.M)


def test_testing_is_a_single_file_seam_selector() -> None:
    assert {p.name for p in TESTING.rglob('*') if p.is_file()} == {'SKILL.md'}
    entry = (TESTING / 'SKILL.md').read_text()
    assert len(entry.splitlines()) < 300
    assert 'run-tests' not in entry


def test_testing_ladder_orders_types_by_seam() -> None:
    entry = (TESTING / 'SKILL.md').read_text()
    front = yaml.safe_load(entry.split('---', 2)[1])
    assert front['name'] == 'testing'
    for word in ('unit', 'integration', 'component', 'e2e'):
        assert re.search(rf'\b{word}\b', front['description'], re.I)
    ladder = entry.split('## Choose the type', 1)[1].split('## Select output', 1)[0]
    types = re.findall(r'(?m)^\| \d+ \| ([a-z0-9]+)', ladder)
    assert types[0] == 'unit'
    order = [t for i, t in enumerate(types) if t not in types[:i]]
    assert order == ['unit', 'integration', 'component', 'e2e']
    component = ' '.join(l for l in ladder.splitlines() if '| component' in l).lower()
    assert 'in-process' in component and 'wiremock' in component and 'docker' in component


def test_testing_strategies_never_change_type_selection() -> None:
    entry = (TESTING / 'SKILL.md').read_text()
    strategies = entry.split('## Strategies', 1)[1].split('## Autonomy', 1)[0]
    assert 'never which type' in strategies
    assert '**reproduce**' in strategies and '**regression**' in strategies


def test_testing_preserves_requested_scope() -> None:
    entry = (TESTING / 'SKILL.md').read_text()
    assert re.search(r'integration request cannot become a unit or component', entry, re.I)
    assert 'full suite cannot become a filtered subset' in entry


def test_cloud_exception_remains_narrow() -> None:
    entry = (TESTING / 'SKILL.md').read_text()
    autonomy = entry.split('## Autonomy', 1)[1].split('## Cloud Safety', 1)[0]
    assert re.search(r'self.cleaning.*narrow', autonomy, re.I)
    assert re.search(r'\b(?:SDK|proxy)\b', autonomy, re.I)
    assert 'CleanUp' in autonomy
    assert re.search(r'confirm first.*other real.cloud', autonomy, re.I)


def test_prove_owns_parallel_prover_spawns_for_claim_batches() -> None:
    root = SKILLS / 'prove'
    entry = (root / 'SKILL.md').read_text()
    assert not (root / 'agents').exists()
    assert re.search(r'`testing` skill.*route `Select`', entry)
    assert not (root / 'tactics').exists()
    assert '**Execute**' not in entry
    assert re.search(r'`subagents` skill.*role `prover`', entry)
    assert re.search(r'`git` skill.*Worktrees', entry)
    assert 'Spawn: none' not in entry
    assert re.search(r'one parallel response', entry)
    assert re.search(r'`prove` skill.*batch', (SKILLS / 'review/playbooks/blast-radius.md').read_text())
