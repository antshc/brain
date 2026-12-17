from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[3] / 'plugins/wf/skills/design'
SKILL = (ROOT / 'playbooks/tasks.md').read_text()


def test_auto_rejected_without_approval_exception():
    assert 'Reject an explicit `auto` argument as unsupported' in SKILL
    assert '[auto]' not in SKILL
    assert 'auto` exception' not in SKILL
    assert 'non-interactive auto mode' not in SKILL
    assert SKILL.count('`auto`') == 2
    assert 'A user typing `auto` is not `caller-auto`' in SKILL
    github = (ROOT / 'references/github.md').read_text()
    github = github.split('## Task operations', 1)[1].split('## Wayfinder operations', 1)[0]
    assert 'auto`' not in github
    assert 'auto`' not in (ROOT.parent / 'co-author/templates/task-template.md').read_text()


def test_online_offline_and_corrections_require_explicit_approval():
    for text in ('MUST NOT', 'until the user explicitly approves the current breakdown',
                 'Any slice change after approval', 'Before approval, only read and draft',
                 'MUST NOT** publish in the same turn as a correction',
                 'confirm the approval guard holds', 'save approved bodies',
                 'label `hitl,{{repoLabel}}`', 'labeled `hitl` and `{{repoLabel}}`'):
        assert text in SKILL
    assert 'Silence, partial feedback, corrections, and ambiguous replies are not approval' in SKILL
    assert 'Offline or partial' in SKILL


def test_publishes_blocker_graph_online_and_offline():
    assert 'acyclic **blocker graph**' in SKILL
    assert 'from blocker to dependent' in SKILL
    assert 'Reject cycles and missing blocker nodes' in SKILL
    assert '`Slice | Blocked by`' in SKILL
    assert '`Task | Blocked by`' in SKILL
    assert 'none` for roots' in SKILL
    assert 'fully qualified issue identities' in SKILL
    assert 'recompute the blocker graph' in SKILL
    assert 'ready frontier' not in SKILL
    assert 'symbolic blocker graph' in SKILL
    assert 'native link confirmed by reread' in SKILL
    github = (ROOT / 'references/github.md').read_text()
    assert 'symbolic blocker graph adjacency (including roots)' in github
    offline = github.split('## Offline task publishing', 1)[1].split('## ', 1)[0]
    assert 'symbolic blocker graph adjacency' in offline
    assert 'ready frontier' not in offline


def test_caller_auto_github_failures_never_publish_offline():
    failures = SKILL.split('**Failures:**', 1)[1]
    assert '**Caller-auto failure:**' in failures
    caller_auto = failures.split('**Caller-auto failure:**', 1)[1].split('**Default-mode failure:**', 1)[0]
    assert 'Never publish offline' in caller_auto
    assert '**Default-mode failure:**' in failures
    assert 'Offline task publishing' in failures.split('**Default-mode failure:**', 1)[1]
