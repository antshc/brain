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
HOW = (ROOT / 'playbooks/how.md').read_text()
WHY = (ROOT / 'playbooks/why.md').read_text()
WEB = (ROOT / 'playbooks/web.md').read_text()
FRAME = (ROOT / 'references/frame.md').read_text()
THOROUGH = (ROOT / 'references/thorough.md').read_text()
LENSES = (ROOT / 'references/lenses.md').read_text()
HUMAN = (ROOT / 'references/human.md').read_text()
CODEBASE_AGENT = REPO / 'plugins/wf/agents/how.agent.md'
ROUTES = {'How': ('playbooks/how.md', 'how'), 'Why': ('playbooks/why.md', 'why'),
          'Web': ('playbooks/web.md', 'web')}


def local_markdown_links(path: Path) -> set[Path]:
    links = set()
    for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        parts = urlsplit(link)
        if not parts.scheme and parts.path.endswith('.md') and not re.search(r'[<>{}]', parts.path):
            links.add((path.parent / unquote(parts.path)).resolve())
    return links


def test_depths_keep_focused_grounding_separate_from_deep_inspection():
    assert 'documentation and code' in HOW
    assert 'For Thorough only, load Thorough and relevant Lenses' in HOW
    assert 'one bounded pass' in HOW
    assert '| `explore` | `how` |' in HOW
    assert '| Default type | `how` |' in HOW
    assert 'How Quick uses built-in `explore` agent with the `how` role' in ENTRY
    assert 'does not prove exhaustive absence' in HOW
    for term in ('NuGet', 'ilspycmd', 'rg -uu', 'call hierarchy', 'Runtime'):
        assert term in THOROUGH
        assert term not in HOW
    assert all(f'## {lens}' in LENSES for lens in ('Behavior', 'Flow', 'Data'))
    for path in ROOT.rglob('*.md'):
        assert not re.search(r'\{[A-Z_]+\}', path.read_text())


def test_how_owns_explanation_and_inline_delivery():
    assert '## Worker brief' in HOW and '## How explanation' in HUMAN
    assert 'router owns synthesis' in HOW
    assert 'trigger to outcome' in HUMAN
    assert 'Synthesize cited worker evidence and apply Delivery' in HOW
    assert 'doc-diagram' in HUMAN and 'doc-diagram' not in HOW
    assert not (ROOT / 'system').exists()


def test_router_maps_each_route_to_its_playbook_and_agent_prompts():
    table = ENTRY.split('## Routing')[1].split('\n## ')[0]
    rows = {row.split('|')[1].strip(): row for row in table.splitlines() if row.startswith('| ') and '---' not in row}
    assert set(rows) - {'Route'} == set(ROUTES)
    for route, (playbook, agent) in ROUTES.items():
        assert f']({playbook})' in rows[route]
        assert f'`{agent}`' in rows[route]


def test_role_prompts_are_playbook_sections_with_model_roles_and_one_guard():
    models = (REPO / 'plugins/wf/install/assets/subagents/SKILL.md').read_text()
    spawning = ENTRY.split('## Spawning agents')[1].split('\n## ')[0]
    assert not (ROOT / 'agents').exists()
    assert 'Only Research spawns route workers' in spawning
    assert 'no nested workers or Research/Challenge invocation' in spawning
    assert '**Before every subagent spawn**' in spawning
    assert '`subagents` skill' in spawning
    assert 'select `lookup` profile' in spawning
    assert '`explore`' in spawning
    assert all(f'`{field}`' in models for field in ('model', 'reasoning_effort', 'context_tier'))
    assert '**Title:** Task-specific' in models
    for route, (path, role) in ROUTES.items():
        assert role in models.split('| lookup |', 1)[1].split('|', 1)[0].strip().split(', ')
        assert 'brief' in (ROOT / path).read_text().lower(), route
    for retired in ('composy', 'cloudy'):
        assert f'| {retired} |' not in models


def test_no_skill_spawns_retired_hunter_or_subagents_dispatch():
    plugin = REPO / 'plugins/wf'
    for path in plugin.rglob('*.md'):
        text = path.read_text()
        assert not re.search(r'`hunter`|\bHunter\b', text), path.relative_to(REPO)
        assert 'Explore request' not in text, path.relative_to(REPO)
        assert not re.search(r"`subagents` skill to dispatch", text), path.relative_to(REPO)
    assert not (plugin / 'skills/subagents/swarm.md').exists()


def test_skill_layout_has_only_routed_playbooks_and_references():
    assert {path.name for path in ROOT.iterdir()} == {'SKILL.md', 'playbooks', 'references'}
    assert {path.name for path in (ROOT / 'playbooks').iterdir()} == {'how.md', 'why.md', 'web.md'}
    assert {path.name for path in (ROOT / 'references').iterdir()} == {
        'frame.md', 'thorough.md', 'lenses.md', 'cloud.md', 'human.md',
    }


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
    assert 'from request text' in ENTRY
    delivery = ENTRY.split('## Delivery')[1]
    assert '`<session>/files/research/<question-slug>.md`' in HUMAN
    assert '`<repository root>/tmp/research/<question-slug>.md`' in HUMAN
    assert 'Explicit destination wins' in HUMAN
    assert 'Return report links only' in HUMAN
    assert 'read reports in full' in HUMAN
    assert 'Model-optimized' in delivery and 'inline evidence' in delivery
    assert 'complete/partial/blocked' in HUMAN


@pytest.mark.parametrize('relative_path', [
    'sketch/SKILL.md',
    'wayfinder/SKILL.md',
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
    assert 'built-in `explore` agent' in caller
    assert '`research` skill' not in caller


def test_delivery_selects_audience_independently_of_route_and_destination():
    delivery = ENTRY.split('## Delivery')[1]
    assert '| Human | User explicitly invokes Research; caller or user asks for human view |' in delivery
    assert '| Model-optimized | Other agent/skill callers, including Design Grill and Sketch |' in delivery
    assert 'Honor an explicit audience request' in delivery
    assert 'Audience is independent of route, depth and destination' in delivery
    assert 'choose the most useful concise output format for the caller' in delivery
    assert 'Return inline evidence unless saving is requested' in delivery
    assert 'honor the requested destination' in delivery
    assert '[Human view](references/human.md) only for this view' in delivery
    assert '`polish` skill' not in ENTRY and '`polish` skill' in HUMAN
    assert 'Save by default' in HUMAN
    assert 'doc-diagram' not in ENTRY + HOW + WHY + WEB
    assert 'model-optimized view' in (SKILLS / 'design/playbooks/grill.md').read_text()
    assert 'model-optimized view' in (SKILLS / 'sketch/SKILL.md').read_text()
    assert 'model-optimized view' in (SKILLS / 'sketch/resolve-open-questions.md').read_text()
    assert 'explicitly request Human view and a saved report' in (SKILLS / 'wayfinder/SKILL.md').read_text()
    assert 'Human view' not in (SKILLS / 'wayfinder/references/research.md').read_text()


def test_how_worker_receives_scoped_context_and_returns_evidence():
    brief = HOW.split('## Worker brief')[1].split('\n## ')[0]
    for field in ('Frame', 'angle', 'depth', 'probes', 'prior evidence', 'runtime authorization'):
        assert field in brief
    assert 'requested worktree/ref' in brief
    assert 'Return concise cited Markdown' in brief
    assert 'next checks' in brief
    assert 'Caller owns its ledger' in brief


def test_router_writes_how_explanation_without_worker():
    assert 'explainy' not in HOW + ENTRY
    assert 'Only the router writes reports' in ENTRY
    assert 'router owns synthesis' in HOW


def test_how_eval_cases_cover_evidence_and_delivery_failures():
    scenarios = json.loads((Path(__file__).parent / 'evals/how-scenarios.json').read_text())
    cases = scenarios['cases']
    ids = [case['id'] for case in cases]
    assert len(ids) == len(set(ids))
    assert {'focused_session', 'discover_ownership', 'cross_repo_handoff', 'nuget_implementation',
            'terminal_and_access_gap', 'provider_runtime_unknown', 'data_engine_specific',
            'requested_revision', 'explicit_docs_outside_git', 'unverified_wire_contract',
            'requested_destinations', 'default_session_destination',
            'conflicting_destinations', 'multiple_reports', 'why_web_session',
            'model_all_routes', 'model_named_destination', 'explicit_user_human',
            'explicit_human_override', 'wayfinder_human', 'grill_sketch_model'} <= set(ids)
    assert all(case['request'] and case['checks'] for case in cases)


def test_standalone_lookups_bypass_research_through_builtin_explore():
    assert not (ROOT / 'explore').exists() and not (ROOT / 'agents/codebase.md').exists()
    routing = ENTRY.split('## Routing')[1].split('\n## ')[0]
    lookup = next(line for line in routing.splitlines() if line.startswith('Simple codebase lookup'))
    assert 'built-in `explore` agent' in lookup and '`how`' not in lookup
    assert 'use Spawning agents' in lookup
    assert all(term in lookup for term in ('explicit route', 'bypass Research routes', '`path:line`', 'inline'))


def test_research_owns_workers_and_existing_callers_route_through_it():
    assert not CODEBASE_AGENT.exists()
    for caller in ('design/playbooks/grill.md', 'wayfinder/SKILL.md',
                   'review/playbooks/hitl.md', 'review/references/investigation.md',
                   'sketch/SKILL.md', 'sketch/resolve-open-questions.md'):
        text = (SKILLS / caller).read_text()
        assert '`research` skill' in text, caller
        assert 'spawn the `how` agent' not in text, caller
    assert 'Model-optimized' in ENTRY and 'inline evidence' in ENTRY
    assert 'For Thorough only, load Thorough and relevant Lenses' in HOW


def test_codebase_dispatch_reuses_cited_contracts_at_their_own_revision():
    assert all(doc in FRAME for doc in ('GLOSSARY.md', 'ARCHITECTURE.md', 'DEPLOYMENT.md'))
    assert 'doc revision separately from source revision' in FRAME
    assert 'dirty content identity' in FRAME
    assert 'check worktree changes first' in FRAME
    assert 'preserving original words, symbols, literals and quotations' in FRAME
    assert 'startup/deployment discovery' in FRAME
    assert 'Missing or ambiguous checkout/ref' in FRAME
    assert 'Prior evidence' in FRAME
    assert 'Frame' in HOW and 'requested worktree/ref' in HOW
    grill = (SKILLS / 'design/playbooks/grill.md').read_text()
    hitl = (SKILLS / 'review/playbooks/hitl.md').read_text()
    assert 'matching loaded index rows' in grill
    assert 'checked-out PR head path' in hitl and 'relevant loaded docs' in hitl


def test_playbooks_spawn_only_bundled_prompt_agents_through_the_recipe():
    spawning = ENTRY.split('## Spawning agents')[1].split('\n## ')[0]
    assert 'other workers use the default type' in spawning
    assert 'use role as name, not agent type' in spawning.lower()
    assert 'selected playbook' in spawning
    for path in ROOT.rglob('*.md'):
        for name in re.findall(r'[Ss]pawn(?:s| one)? `([a-z]+)` agent', path.read_text()):
            assert name in {'how', 'why', 'web', 'explore'}, (path.relative_to(ROOT), name)
    assert not list((REPO / 'plugins/wf/agents').glob('hunt*')) and not (SKILLS / 'explore-codebase').exists()


def test_long_research_resources_open_with_contents():
    for path in ROOT.rglob('*.md'):
        text = path.read_text()
        if path.name != 'SKILL.md' and len(text.splitlines()) > 100:
            assert '\n## Contents\n' in text, path.relative_to(ROOT)


def test_why_and_web_select_sources_only_by_trigger():
    assert '| Git | Always |' in WHY
    assert '| Jira | Linked key/URL or work-item question |' in WHY
    assert '| Confluence | Linked page or design/ADR/HLD question |' in WHY
    assert 'additional leads' in WHY and 'Anchor depth' in WHY
    assert 'Select tools and skills from source and context' in WHY
    assert 'Resolve Jira/Confluence access before dispatch' in WHY
    assert not re.search(r'`[^`]+` skill', WHY)
    assert 'neither otherwise' in WEB
    assert 'one worker per provider when both' in WEB
    cloud = (ROOT / 'references/cloud.md').read_text()
    assert '](references/cloud.md)' in ENTRY
    assert 'Cloud reference for AWS or Azure' in WEB
    for term in ('AWS Knowledge/documentation MCP', 'Azure MCP', 'Microsoft Learn MCP', 'read-only', 'AWS/Azure CLI'):
        assert term in cloud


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
    assert 'Default evidence includes documentation and code' in HOW
    assert 'consulted documentation indexes and coverage' in HOW.lower()


def test_research_router_has_no_wayfinder_route():
    assert not (ROOT / 'wayfinder').exists()
    assert '/research wayfinder' not in ENTRY
    assert 'Route: Wayfinder' not in ENTRY
    assert (SKILLS / 'wayfinder/SKILL.md').is_file()
    assert (SKILLS / 'github/references/wayfinder.md').is_file()
