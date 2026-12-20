from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / 'plugins/wf/skills'
ROOT = SKILLS / 'research'
ENTRY = (ROOT / 'SKILL.md').read_text()
HOW = (ROOT / 'how/how.md').read_text()
INSPECTION = (ROOT / 'how/inspection.md').read_text()
REPORT = (ROOT / 'how/report.md').read_text()
PROMPT = (ROOT / 'how/explorer-prompt.md').read_text()
ROLES = {'why': ('why/why.md', 'Investigator brief'), 'web': ('web/web.md', 'Brief')}
CODEBASE_AGENT = REPO / 'plugins/wf/agents/how.agent.md'
ROUTES = {'How': ('how/how.md', ('how',)), 'Why': ('why/why.md', ('why',)),
          'Web': ('web/web.md', ('web',))}


def role_prompt(role: str) -> str:
    path, heading = ROLES[role]
    text = (ROOT / path).read_text()
    if heading is None:
        return text
    start = re.search(rf'^## {re.escape(heading)}\n', text, re.M).end()
    end = re.compile(r'^## ', re.M).search(text, start)
    return text[start:end.start() if end else None]



def local_markdown_links(path: Path) -> set[Path]:
    links = set()
    for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        parts = urlsplit(link)
        if not parts.scheme and parts.path.endswith('.md') and not re.search(r'[<>{}]', parts.path):
            links.add((path.parent / unquote(parts.path)).resolve())
    return links


def test_inspection_uses_natural_language_and_slim_codebase_brief():
    agent = PROMPT + (ROOT / 'how/quick.md').read_text() + (ROOT / 'how/thorough.md').read_text()
    for obsolete in ('Task prefixes', 'Task prefix |', 'Exact literal X', 'Symbol Type.Member', 'Names unknown:', 'Flow from {FROM}'):
        assert obsolete not in INSPECTION + PROMPT + agent, obsolete
    assert 'bounded natural-language question' in INSPECTION
    assert 'known symbols or exact literals, flow boundaries, and expected evidence' in INSPECTION
    assert 'Preserve original spelling' in INSPECTION
    assert '{FROM} and {TO}' in PROMPT
    assert 'bounded follow-ups may select Quick' in INSPECTION
    assert '`thorough` when every relevant variant' in INSPECTION
    assert '`medium`' not in INSPECTION + HOW + PROMPT
    assert '`quick` for a focused pass' in HOW
    assert 'Search depth — {DEPTH}' in PROMPT
    assert 'read contracts first' not in PROMPT
    assert '@research' not in INSPECTION
    for path in ROOT.rglob('*.md'):
        assert '@shape' not in path.read_text(), path.relative_to(ROOT)


def test_report_is_separate_from_the_how_procedure():
    assert REPORT.index('## Answer') < REPORT.index('## How it works')
    assert '## Workflow' in HOW
    assert 'how/how.md' in ENTRY and 'how/report.md' in ENTRY
    assert not (ROOT / 'system').exists()


def test_router_maps_each_route_to_its_playbook_and_agent_prompts():
    table = ENTRY.split('## Routing')[1].split('\n## ')[0]
    rows = {row.split('|')[1].strip(): row for row in table.splitlines() if row.startswith('| ') and '---' not in row}
    assert set(rows) - {'Route'} == set(ROUTES)
    for route, (playbook, agents) in ROUTES.items():
        assert f']({playbook})' in rows[route], route
        for agent in agents:
            assert f'`{agent}`' in rows[route], (route, agent)
    for removed in ('## Explore request', '## Constraints', '## Conditional resources', '## Gotchas',
                    '## Dispatch and delivery', '## Generic brief', '| Graphify |'):
        assert removed not in ENTRY, removed


def test_role_prompts_are_playbook_sections_with_model_roles_and_one_guard():
    models = (REPO / 'plugins/wf/install/assets/subagents/SKILL.md').read_text()
    spawning = ENTRY.split('## Spawning agents')[1].split('\n## ')[0]
    assert not (ROOT / 'agents').exists()
    assert 'Research route worker: never load the research or challenge skill or spawn subagents' in spawning
    for role, (path, heading) in ROLES.items():
        prompt = role_prompt(role)
        assert '{QUESTION}' in prompt, role
        assert f'`{role}`' in spawning and f']({path})' in spawning, role
        if heading:
            assert f'section {heading}' in spawning, role
        assert f'| {role} |' in models, role
    for retired in ('composy', 'cloudy'):
        assert f'| {retired} |' not in models, retired
    assert 'Only this skill spawns route workers' in ENTRY
    assert '| how |' in (REPO / 'plugins/wf/install/assets/subagents/SKILL.md').read_text()
    assert '| `how` | [Explorer prompt](how/explorer-prompt.md)' in spawning
    assert 'exactly one depth prompt' in spawning
    assert 'Never pass Thorough instructions to Quick' in spawning
    assert 'select the model, effort, and configured context tier for a named subagent role' in spawning
    assert 'pass the resolved model as `model`, effort as `reasoning_effort`, and configured tier as `context_tier`' in spawning


def test_no_skill_spawns_retired_hunter_or_subagents_dispatch():
    plugin = REPO / 'plugins/wf'
    for path in plugin.rglob('*.md'):
        text = path.read_text()
        assert not re.search(r'`hunter`|\bHunter\b', text), path.relative_to(REPO)
        assert 'Explore request' not in text, path.relative_to(REPO)
        assert not re.search(r"`subagents` skill to dispatch", text), path.relative_to(REPO)
    assert not (plugin / 'skills/subagents/swarm.md').exists()


def test_every_bundled_markdown_resource_is_reachable_directly_from_entry():
    entry_links = local_markdown_links(ROOT / 'SKILL.md')
    resources = set(ROOT.rglob('*.md')) - {ROOT / 'SKILL.md'}
    assert resources <= entry_links
    for path in ROOT.rglob('*.md'):
        for linked in local_markdown_links(path):
            assert linked.is_file(), f'{path.relative_to(ROOT)} -> {linked}'
            assert linked.is_relative_to(ROOT), f'cross-skill resource: {linked}'


def test_research_routes_have_no_default_artifact_locations():
    for path in ROOT.rglob('*.md'):
        content = path.read_text()
        for obsolete in ('docs/research/', '<slug>-chain.md', '<slug>-data.md', '<slug>-<provider>.md'):
            assert obsolete not in content, f'{path.relative_to(ROOT)}: {obsolete}'


def test_request_is_the_only_input_and_reports_default_to_the_session():
    request = ENTRY.split('## Request')[1].split('\n## ')[0]
    assert set(re.findall(r'`(@\w+)`', request)) == set()
    for removed in ('@mode', '@whyDepth', '@researchScope', '@outputPath', '@outputBase', '@outputShape', '## Inputs'):
        assert removed not in ENTRY, removed
    delivery = ENTRY.split('## Delivery')[1].split('\n## ')[0]
    assert '`<session>/files/research/<question-slug>.md`' in delivery
    assert 'Return only report pointers, as clickable links, never findings inline' in delivery
    assert 'read each in full before using its findings' in delivery
    assert 'Explore' not in delivery
    assert 'A location named in the request wins' in delivery


@pytest.mark.parametrize('relative_path', [
    'sketch/SKILL.md',
    'design/playbooks/wayfinder.md',
    'review/playbooks/blast-radius.md',
    'review/playbooks/hitl.md',
    'install/assets/factory-mode/SKILL.md',
    'design/playbooks/grill.md',
])
def test_research_callers_name_destinations_in_the_request(relative_path: str):
    root = SKILLS if not relative_path.startswith('install/') else REPO / 'plugins/wf'
    caller = (root / relative_path).read_text()
    for removed in ('@mode', '@whyDepth', '@researchScope'):
        assert removed not in caller, (relative_path, removed)
    assert '.md' in caller


@pytest.mark.parametrize('relative_path', [
    'polish/playbooks/toi.md',
    'polish/playbooks/bug.md',
    'architecture-records/SKILL.md',
    'architecture-records/playbooks/concept.md',
    'architecture-records/playbooks/define-concept.md',
])
def test_lookup_callers_spawn_explore_directly(relative_path: str):
    caller = (SKILLS / relative_path).read_text()
    assert 'built-in `explore` subagent' in caller
    assert '`research` skill' not in caller


def test_explorer_accepts_evidence_without_path_policy():
    for field in ('QUESTION', 'EXPLORATION_ANGLE', 'TARGETS_OR_REFS', 'DEPTH', 'LENS_AND_CHECKS'):
        assert f'{{{field}}}' in PROMPT
    assert not re.search(r'\{(?:OUTPUT_PATH|OUTPUT_ARTIFACT)\}', PROMPT)


def test_router_writes_how_explanation_without_worker():
    assert 'explainy' not in HOW + REPORT + ENTRY
    assert not re.search(r'\{[A-Z_]+\}', REPORT)


def test_how_eval_cases_cover_evidence_and_delivery_failures():
    scenarios = json.loads((Path(__file__).parent / 'evals/how-scenarios.json').read_text())
    cases = scenarios['cases']
    ids = [case['id'] for case in cases]
    assert len(ids) == len(set(ids))
    assert {'focused_session', 'discover_ownership', 'cross_repo_handoff', 'nuget_implementation',
            'terminal_and_access_gap', 'provider_runtime_unknown', 'data_engine_specific',
            'requested_revision', 'explicit_docs_outside_git', 'unverified_wire_contract',
            'requested_destinations', 'default_session_destination',
            'conflicting_destinations', 'multiple_reports', 'why_web_session'} <= set(ids)
    assert all(case['request'] and case['checks'] for case in cases)


def test_standalone_lookups_bypass_research_through_builtin_explore():
    assert not (ROOT / 'explore').exists() and not (ROOT / 'agents/codebase.md').exists()
    routing = ENTRY.split('## Routing')[1].split('\n## ')[0]
    lookup = next(line for line in routing.splitlines() if line.startswith('Simple codebase lookup'))
    assert 'built-in `explore` agent' in lookup and '`how`' not in lookup
    assert all(term in lookup for term in ('explicit route', 'bypass Research routes', '`path:line`', 'inline'))


def test_research_owns_workers_and_existing_callers_route_through_it():
    assert not CODEBASE_AGENT.exists()
    for caller in ('design/playbooks/grill.md', 'design/playbooks/wayfinder.md',
                   'review/playbooks/hitl.md', 'review/references/investigation.md',
                   'sketch/SKILL.md', 'sketch/resolve-open-questions.md'):
        text = (SKILLS / caller).read_text()
        assert '`research` skill' in text, caller
        assert 'spawn the `how` agent' not in text, caller
    assert 'Internal How lookup' in ENTRY and 'inline evidence' in ENTRY
    assert 'exactly one depth prompt' in HOW


def test_codebase_dispatch_reuses_cited_contracts_at_their_own_revision():
    frame = ENTRY.split('## Frame')[1].split('\n## ')[0]
    spawning = ENTRY.split('## Spawning agents')[1].split('\n## ')[0]
    assert 'Contracts read:' not in frame
    assert 'Targets: <name> → <absolute path> [@ <ref>]' in frame
    assert 'Docs: <checkout root> @ <revision>' in frame
    assert 'Contracts: <fact or excerpt> (<path:line>' in frame
    assert 'content identity if known' in frame
    assert 'Check worktree changes before reuse' in frame
    assert all(doc in frame for doc in ('GLOSSARY.md', 'ARCHITECTURE.md', 'DEPLOYMENT.md'))
    assert 'Keep literals, symbols, and quoted text verbatim' in frame
    assert 'local startup/deployment discovery' in frame
    assert 'Missing or ambiguous named checkout or ref' in frame
    assert 'frame, checkout/ref, docs root/revision' in spawning
    assert 'reusable evidence or ledger context' in ENTRY or 'reusable evidence' in spawning
    assert 'default `thorough`' in spawning
    assert "Pass the router's Frame with every `how` task" in HOW
    grill = (SKILLS / 'design/playbooks/grill.md').read_text()
    hitl = (SKILLS / 'review/playbooks/hitl.md').read_text()
    assert 'matching loaded index rows' in grill
    assert 'checked-out PR head path' in hitl and 'relevant loaded docs' in hitl


def test_playbooks_spawn_only_bundled_prompt_agents_through_the_recipe():
    spawning = ENTRY.split('## Spawning agents')[1].split('\n## ')[0]
    assert '| `how` | [Explorer prompt]' in spawning
    assert 'use `<name>` only as the role and display name, never as agent type or `agentName`' in spawning
    assert 'Spawn a skill-capable general-purpose worker' in spawning
    assert 'Read the role\'s prompt in full' in spawning
    for path in ROOT.rglob('*.md'):
        for name in re.findall(r'[Ss]pawn(?:s| one)? `([a-z]+)`', path.read_text()):
            assert name == 'how' or name in ROLES, (path.relative_to(ROOT), name)
    assert not list((REPO / 'plugins/wf/agents').glob('hunt*')) and not (SKILLS / 'explore-codebase').exists()


def test_long_research_resources_open_with_contents():
    for path in ROOT.rglob('*.md'):
        text = path.read_text()
        if path.name != 'SKILL.md' and len(text.splitlines()) > 100:
            assert '\n## Contents\n' in text, path.relative_to(ROOT)


@pytest.mark.parametrize('playbook, resources', [
    ('why/why.md', ('why/source-control.md', 'why/atlassian.md')),
    ('web/web.md', ('web/aws.md', 'web/azure.md')),
])
def test_why_and_web_load_sources_only_by_trigger(playbook: str, resources: tuple[str, ...]):
    table = (ROOT / playbook).read_text().split('## Conditional resources')[1].split('\n## ')[0]
    for resource in resources:
        assert (ROOT / resource).is_file(), resource
        assert re.search(rf'^\| [^|]+ \| `{re.escape(resource)}`( \([A-Za-z]+\))? \|$', table, re.M), resource


def test_grill_integrates_delegated_evidence_without_claiming_parent_reads():
    grill = (SKILLS / 'design/playbooks/grill.md').read_text()
    ledger = (SKILLS / 'design/references/track-ledger.md').read_text()
    closing = (SKILLS / 'design/references/closing-sweep.md').read_text()

    assert 'bounded architecture and code grounding' in grill
    assert 'relevant ledger context' in grill
    assert 'read governing record bodies before treating policy as settled' in grill
    assert 'consulted records and index coverage separately from parent body reads and validated index counts' in grill
    assert 'MUST use that operation\'s Python loader' in grill
    assert 'consulted by How' in ledger
    assert 'exclude them from opened counts' in ledger
    assert 'not in the validated `Index loaded` header' in ledger
    assert 'Delegated reads do not establish validated coverage' in closing
    assert 'How investigates relevant docs and code by default' in ENTRY
    assert 'consulted documentation indexes/coverage' in PROMPT.lower()


def test_research_wayfinder_removed_but_design_wayfinder_preserved():
    assert not (ROOT / 'wayfinder').exists()
    assert '/research wayfinder' not in ENTRY
    assert 'Route: Wayfinder' not in ENTRY
    assert (SKILLS / 'design/playbooks/wayfinder.md').is_file()
    assert (SKILLS / 'github/references/wayfinder.md').is_file()
