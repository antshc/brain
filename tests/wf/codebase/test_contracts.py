from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
HOW = REPO / 'plugins/wf/skills/research/how'
SHARED = (HOW / 'explorer-prompt.md').read_text()
QUICK = (HOW / 'quick.md').read_text()
THOROUGH = (HOW / 'thorough.md').read_text()


def test_exploration_role_is_not_registered():
    assert not (REPO / 'plugins/wf/agents/how.agent.md').exists()
    assert not (REPO / 'plugins/wf/skills/explore-codebase').exists()
    assert not (REPO / 'plugins/wf/agents/hunty.agent.md').exists()


def test_shared_worker_is_read_only_and_never_nests():
    assert '**MUST NOT** edit' in SHARED and 'clones or fetches' in SHARED
    assert '**MUST NOT** spawn subagents' in SHARED
    for skill in ('research', 'challenge', 'architecture-records'):
        assert f'`{skill}`' in SHARED
    assert 'Never write a caller' in SHARED


def test_both_depths_read_documentation_and_source():
    for term in ('ARCHITECTURE.md', 'GLOSSARY.md', 'DEPLOYMENT.md', 'building-block indexes',
                 'Trigger clauses', 'ADRs and Concepts', 'conditions and exceptions'):
        assert term in SHARED
    assert 'Direct reads do not constitute validated index completeness' in SHARED
    assert 'consulted documentation indexes/coverage' in SHARED.lower()
    assert 'Read relevant documentation per the shared prompt' in QUICK
    assert '## Documentation depth' in THOROUGH
    assert 'docs and source revisions separately' in SHARED


def test_quick_preserves_vscode_explore_shape_and_attribution():
    for heading in ('Search Strategy', 'Speed Principles', 'Output'):
        assert f'## {heading}\n' in QUICK
    assert 'broad to narrow' in QUICK
    assert 'Make targeted searches, not exhaustive sweeps' in QUICK
    assert 'report the gap; do not escalate' in QUICK
    assert 'Microsoft VS Code Explore' in QUICK
    assert 'MIT License' in (HOW / 'explore-license.txt').read_text()


def test_expensive_checks_are_thorough_only():
    for term in ('rg -uu', 'rg -F', 'rg --files', 'go-to-definition', 'find-references', 'call hierarchy',
                 'project.assets.json', 'ilspycmd', 'decompiled implementation', 'runtime checks',
                 'Cross-deployable handoff', 'serializer', 'Multi-repo', 'NOT FOUND'):
        assert term in THOROUGH, term
        assert term not in QUICK + SHARED, term
    assert 'official sources without sudo' in THOROUGH
    assert 'verify release checksums' in THOROUGH
    assert 'Inaccessible source is a gap, not a terminal' in THOROUGH
    assert 'MUST NOT' in THOROUGH and 'rg … || grep …' in THOROUGH
    assert 'never substitute another checkout or remote source' in SHARED
