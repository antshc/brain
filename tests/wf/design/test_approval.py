from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[3] / 'plugins/wf/skills/design'
SKILL = (ROOT / 'playbooks/tasks.md').read_text()


def test_auto_rejected_without_approval_exception():
    assert 'Reject an explicit `auto` argument as unsupported' in SKILL
    assert '[auto]' not in SKILL
    assert 'auto` exception' not in SKILL
    assert 'non-interactive auto mode' not in SKILL
    assert SKILL.count('`auto`') == 1
    github = (ROOT / 'references/github.md').read_text()
    github = github.split('## Task operations', 1)[1].split('## Wayfinder operations', 1)[0]
    assert 'auto`' not in github
    assert 'auto`' not in (ROOT.parent / 'write/templates/task-template.md').read_text()


def test_online_offline_and_corrections_require_explicit_approval():
    for text in ('MUST NOT', 'until the user explicitly approves the current breakdown',
                 'Any slice change after approval', 'Before approval, only read and draft',
                 'MUST NOT** publish in the same turn as a correction',
                 'confirm the approval guard holds', 'save approved bodies',
                 'label `hitl,{{repoLabel}}`', 'labeled `hitl` and `{{repoLabel}}`'):
        assert text in SKILL
    assert 'Silence, partial feedback, corrections, and ambiguous replies are not approval' in SKILL
    assert 'Offline or partial' in SKILL


def test_publishes_an_ordered_stack_online_and_offline():
    assert 'one linear **stack**, bottom first' in SKILL
    assert 'blocked by its predecessor only' in SKILL
    assert '**Merge safety**' in SKILL and 'toggle, default off' in SKILL
    assert '`# | Slice | Toggle`' in SKILL and '`# | Task | Toggle`' in SKILL
    assert 'fully qualified issue identities' in SKILL
    assert 'recompute the order' in SKILL
    assert 'save approved bodies and the stack order' in SKILL
    assert 'natively blocked by its predecessor, confirmed by reread' in SKILL
    for stale in ('blocker graph', 'ready frontier', 'concurrently', '`file` conflict'):
        assert stale not in SKILL
    github = (ROOT / 'references/github.md').read_text()
    assert 'the stack order (slice IDs bottom first)' in github
    assert 'ready frontier' not in github
