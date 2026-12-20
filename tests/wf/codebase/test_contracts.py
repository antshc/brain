from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
ROOT = REPO / 'plugins/wf/skills/research'
ENTRY = (ROOT / 'SKILL.md').read_text()
SHARED = (ROOT / 'playbooks/how.md').read_text()
FRAME = (ROOT / 'references/frame.md').read_text()
QUICK = (ROOT / 'references/quick.md').read_text()
THOROUGH = (ROOT / 'references/thorough.md').read_text()
LENSES = (ROOT / 'references/lenses.md').read_text()


def test_exploration_role_is_not_registered():
    assert not (REPO / 'plugins/wf/agents/how.agent.md').exists()
    assert not (REPO / 'plugins/wf/skills/explore-codebase').exists()
    assert not (REPO / 'plugins/wf/agents/hunty.agent.md').exists()


def test_shared_worker_is_read_only_and_never_nests():
    assert 'Read-only' in SHARED and 'no builds, restores or repository changes' in SHARED
    assert 'no nested workers or Research/Challenge invocation' in ENTRY
    assert all('architecture-records' not in path.read_text() for path in ROOT.rglob('*.md'))
    assert 'Caller owns its ledger' in SHARED
    assert 'without substitution or remote lookup, clone or fetch' in SHARED


def test_both_depths_read_documentation_and_source():
    for term in ('ARCHITECTURE.md', 'GLOSSARY.md', 'DEPLOYMENT.md'):
        assert term in FRAME
    for term in ('ADRs', 'Concepts', 'building-block records', 'Trigger conditions', 'exceptions'):
        assert term in SHARED
    assert 'Delegated reads are not validated index counts' in SHARED
    assert 'documentation and code' in SHARED
    assert 'documentation indexes' in QUICK and 'source sections' in QUICK
    assert '## Documentation and targets' in THOROUGH
    assert 'doc revision separately from source revision' in FRAME


def test_quick_is_an_independent_bounded_exploration():
    assert 'bounded question' in QUICK
    assert 'Return as soon as the evidence settles the question' in QUICK
    assert 'does not prove exhaustive absence' in QUICK
    assert 'one bounded pass' in SHARED
    assert not list(ROOT.rglob('explore-license.txt'))
    assert 'Microsoft VS Code Explore' not in QUICK


def test_expensive_checks_are_thorough_only():
    for term in ('rg -uu', 'call hierarchy', 'project.assets.json', 'ilspycmd', 'NuGet'):
        assert term in THOROUGH
        assert term not in QUICK
    for term in ('official sources without sudo', 'verify provided checksums',
                 'inaccessible source is a gap', 'authorized read-only checks', 'git grep'):
        assert term in THOROUGH
    assert 'serializer output' in LENSES
    assert 'sender, receiver, compatible wire contract and shared binding' in THOROUGH
    assert 'without substitution or remote lookup, clone or fetch' in SHARED
