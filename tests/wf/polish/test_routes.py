from pathlib import Path
import re


SKILLS = Path(__file__).resolve().parents[3] / 'plugins/wf/skills'
ROOT = SKILLS / 'polish'
PROSE_ROUTES = ('tighten', 'guide', 'steps', 'findings', 'github', 'message')
ARTIFACT_ROUTES = ('story', 'task', 'bug', 'spec', 'hld', 'toi', 'research', 'bottom-line', 'root-cause', 'doc')


def test_every_route_is_in_the_routing_table_and_its_references_exist():
    entry = (ROOT / 'SKILL.md').read_text()
    for route in PROSE_ROUTES + ARTIFACT_ROUTES:
        assert f'| `{route}` |' in entry
    for retired in ('how-to', 'report', 'documentation', 'unslop'):
        assert f'| `{retired}` |' not in entry
    for link in ('styles/contributing.md', 'styles/communication.md',
                 'styles/ambiguity-global-english.md', 'styles/reporting.md',
                 'references/artifacts.md', 'references/decisions.md', 'styles/tighten.md'):
        assert f']({link})' in entry
        assert (ROOT / link).is_file()
    assert not (ROOT / 'references/docs-and-prs.md').exists()
    assert not (ROOT / 'references/unslop.md').exists()
    assert not (SKILLS / 'writing-style').exists()


def test_one_writing_skill_owns_every_route():
    for retired in ('write-work', 'write-document', 'draft-artifact'):
        assert not (SKILLS / retired).exists()
    front = (ROOT / 'SKILL.md').read_text().split('---', 2)[1]
    assert 'Not for implementation, tests' in ' '.join(front.split())


def test_resources_are_local_and_directly_disclosed():
    entry = (ROOT / 'SKILL.md').read_text()
    linked = {target.split('#', 1)[0] for target in re.findall(r'\]\(([^)]+)\)', entry)}
    resources = {path.relative_to(ROOT).as_posix() for folder in ('playbooks', 'references', 'styles', 'templates')
                 for path in (ROOT / folder).glob('*.md')}
    assert resources <= linked
    for target in linked:
        assert (ROOT / target).resolve().is_relative_to(ROOT.resolve())
        assert (ROOT / target).is_file()
    assert {path.stem for path in (ROOT / 'playbooks').glob('*.md')} == set(ARTIFACT_ROUTES)


def test_sharpen_includes_restatement_before_rewriting():
    sharpen_root = SKILLS / 'sharpen'
    entry = (sharpen_root / 'SKILL.md').read_text()
    assert '## Workflow' in entry
    assert "Restate internally what you think the user's goals are" in entry
    assert entry.index('Restate internally') < entry.index('Make the task deeper')
    assert 'Make the task deeper, not bigger.' in entry
    assert 'prototype choices an experiment can settle' in entry
    assert 'Return only the rewritten prompt.' in entry
    assert 'Do not print this restatement.' in entry
    assert 'route' not in entry.split('---', 2)[1]
    assert not (sharpen_root / 'references/sharpen.md').exists()
    assert not (sharpen_root / 'references/in-your-own-words.md').exists()
    assert not (sharpen_root / 'references/rephrase.md').exists()


def test_artifact_routes_refine_prose_without_reloading_the_skill():
    entry = (ROOT / 'SKILL.md').read_text()
    doc = (ROOT / 'playbooks/doc.md').read_text()
    assert 'MUST NOT** reload this skill' in entry
    assert 'Internal prose hand-offs keep the artifact active' in entry
    assert '`polish` skill' not in doc
    for route in ('`guide`', '`steps`'):
        assert route in doc
    assert "router's Internal hand-offs" in doc
    assert "nonprocedural prose" in doc
    assert "Tighten each passage once" in doc


def test_artifact_routes_always_tighten_and_keep_formatting():
    entry = (ROOT / 'SKILL.md').read_text()
    tighten = (ROOT / 'styles/tighten.md').read_text()
    assert 'Every artifact `draft` or `update` **MUST** apply `tighten`' in entry
    assert "router's Tighten pass" in (ROOT / 'references/artifacts.md').read_text()
    assert "once per authored passage" in entry
    assert "Read [Ambiguity](styles/ambiguity-global-english.md) once" in entry
    assert '**Formatting is structure, not wording.**' in tighten


def test_callers_select_the_authoring_route():
    callers = (
        'git/references/commit-messages.md', 'github/tactics/pull-requests.md',
        'github/tactics/reviews.md', 'review/playbooks/blast-radius.md',
    )
    for caller in callers:
        text = (SKILLS / caller).read_text()
        route = 'findings' if caller.endswith('blast-radius.md') else 'github'
        assert '`polish` skill' in text and f'route `{route}`, ' in text
        assert '**Unslop only**' not in text
        assert '**Write a PR description or commit message**' not in text


def test_polish_description_scopes_automatic_invocation():
    entry = (ROOT / 'SKILL.md').read_text()
    frontmatter = entry.split('---', 2)[1]
    description = ' '.join(frontmatter.split('description: >-', 1)[1].split('argument-hint:', 1)[0].split())
    assert 'name: polish' in frontmatter
    assert 'Author user stories' in description
    assert 'task descriptions' in description
    assert 'implementation tasks' not in description
    assert 'Use for drafting, editing' in description
    assert 'Not for implementation, tests or workflow execution' in description
    assert 'pull request (PR) descriptions and comments' in description
    assert not (SKILLS / 'write').exists()
