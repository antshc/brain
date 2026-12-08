from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest


REPO = Path(__file__).resolve().parents[3]
ROOT = REPO / 'plugins/wf/skills/implement'
MAIN = (ROOT / 'SKILL.md').read_text()
FACTORY = REPO / 'plugins/wf/install/assets/factory-mode'
CODEY = REPO / 'plugins/wf/agents/codey.agent.md'


BREAKDOWN = (ROOT / 'references/breakdown.md').read_text()
PREPARE = MAIN.split('## Prepare the run\n')[1].split('## Execute the task graph\n')[0]
GRAPH = MAIN.split('## Execute the task graph\n')[1].split('## Finalize and hand off\n')[0]
FINALIZE = MAIN.split('## Finalize and hand off\n')[1].split('## Helpers and gotchas\n')[0]
PUBLICATION = (ROOT / 'references/publication.md').read_text()
EXECUTION = (ROOT / 'references/execution.md').read_text()
FALLBACK = '# Reference loading' + (ROOT / 'agents/implementer.md').read_text().split('\n# Reference loading', 1)[1]
HANDOFF = PUBLICATION.split('## Implementation handoff\n', 1)[1].split('\n## ', 1)[0]
SEQUENTIAL = EXECUTION.split('## Sequential\n', 1)[1].split('\n## ', 1)[0]
PARALLEL = EXECUTION.split('## Parallel\n', 1)[1].split('\n## Preserve', 1)[0]


def launch_section(role):
    return (ROOT / f'agents/{role}.md').read_text().split('\n# Reference loading', 1)[0]


PLANNER_LAUNCH = launch_section('planner')
IMPLEMENTER_LAUNCH = launch_section('implementer')
GITHUB = '\n'.join((ROOT / path).read_text() for path in ('SKILL.md', 'references/publication.md', 'references/breakdown.md'))


def test_exact_layout_and_local_links():
    assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts} == {
        'SKILL.md', *(f'agents/{role}.md' for role in ('planner', 'chore', 'implementer')),
        *(f'references/{name}.md' for name in ('breakdown', 'execution', 'publication')),
    }
    for path in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in target or '{{' in target or target.startswith('docs/'):
                continue
            assert (path.parent / target.split('#')[0]).exists(), (path, target)


def test_input_detection_modes_and_read_only_existing_graph_analysis():
    assert 'mode=plan' not in MAIN
    assert PREPARE.index('validate the input, mode, worker cap') < PREPARE.index('*Prepare Plan*')
    assert '`sequential` by default' in MAIN and '`parallel` is experimental' in MAIN
    assert 'Existing tasks → launch the planner in read-only `analyze` mode' in PREPARE
    assert 'Zero tasks → follow *Breakdown Initiative*' in PREPARE
    assert "Follow only the chosen mode's section" in GRAPH
    assert '(./references/execution.md)' in GRAPH and '(./references/execution.md)' not in PREPARE
    for mode in ('*Sequential*', '*Parallel*'):
        assert mode in GRAPH and f'## {mode.strip("*")}' in EXECUTION
    assert '*Resume publication* in [publication.md](./references/publication.md)' in PREPARE


def test_plan_branch_is_answered_validated_persisted_and_read_back():
    prepare = BREAKDOWN.split('## Prepare Plan')[1].split('## Breakdown Initiative')[0]
    for text in ('target repository, target/base branch, and initiative ID',
                 '**MUST NOT** silently substitute the repository default branch',
                 'reads back title prefix and routing', 'records `BASE_COMMIT`',
                 'without `--pin-base`', 'the pinned base is retained'):
        assert text in prepare
    assert prepare.index('--pin-base') < prepare.index('`GH_TOOL spec create`')


@pytest.mark.parametrize('role,old,required', [
    ('planner', 'plan', ('breakdown',)),
    ('verifier', 'verify', ()),
    ('chore', 'chore', ()),
    ('implementer', 'implement', ()),
])
def test_agent_migration_and_absolute_load_contract(role, old, required):
    owner = FACTORY if role == 'verifier' else ROOT
    body = FALLBACK if role == 'implementer' else (owner / f'agents/{role}.md').read_text()
    assert not body.startswith('---')
    for value in ('Before task actions', 'requiredReferences',
                  'referencesRoot', 'absolute', 'unreadable', 'failed', 'Never launch subagents'):
        assert value in body
    if required:
        assert 'referenceManifest' in body
    for value in required:
        assert f'`{value}`' in body
    expected = {'planner': (['baseCommit',
                  'harnessRoot',
                  'implementationDetails',
                  'notesDir',
                  'sourceRoot',
                  'specFile',
                  'specRef'],
                 None),
     'verifier': (['commitsFile',
                   'commitSubjectPrefix',
                   'evidenceDir',
                   'featureBranch',
                   'pullRequestUrl',
                   'specFile',
                   'targetBranch',
                   'ticketFiles',
                   'verificationSkills',
                   'worktreePath'],
                  'bf82dd8421283a88d6a5f27a9ad31d4dfb259c5920b162b111832bbdaa58aaa9'),
     'chore': (['baseCommit',
                'commitSubjectPrefix',
                'diffDir',
                'featureBranch',
                'historyTip',
                'pullRequestUrl',
                'worktreePath'],
               '467273bacfabbe4a0bb79676a0892d379d49791e5dce52ff5988ef5b3d803dcc'),
     'implementer': (['baseCommit', 'historyTip', 'specArtifactsDir', 'ticketFile', 'ticketRef', 'worktreePath'],
                     None)}
    placeholders, response_hash = expected[role]
    assert set(placeholders) <= set(re.findall(r"\{\{([^}|]+)(?:\|[^}]*)?\}\}", body))
    responses = "\n".join(re.findall(r"```json\n(.*?)\n```", body, re.S))
    if response_hash is not None:
        assert hashlib.sha256(responses.encode()).hexdigest() == response_hash


def test_launch_manifest_has_every_reference_and_role():
    handoff = MAIN.split('### Subagent launch contract')[1].split('### Worker authority')[0]
    for role in ('planner', 'chore', 'implementer'):
        assert f'(./agents/{role}.md)' in MAIN
    for phrase in ('absolute `AGENTS_ROOT` and `REFERENCES_ROOT`', 'from the skill directory',
                   'before changing into a worktree', 'all reference Markdown paths keyed relative to the root',
                   '`requiredReferences` to the absolute paths for the launch', 'fill its placeholders'):
        assert phrase in handoff
    refs = {role: launch_section(role).split(' · refs ', 1)[1].split(' · ', 1)[0] for role in ('planner', 'chore', 'implementer')}
    assert refs['planner'].startswith('`breakdown`') and (ROOT / 'references/breakdown.md').is_file()
    assert refs['chore'] == refs['implementer'] == 'none'
    assert 'none in `analyze`' in PLANNER_LAUNCH


def test_wf_codey_is_registered_for_implementation_tasks():
    plugin = json.loads((CODEY.parent.parent / 'plugin.json').read_text())
    assert plugin['agents'] == ['./agents']
    frontmatter = CODEY.read_text().split('---', 2)[1]
    assert 'name: codey' in frontmatter
    assert 'Implement and verify code in any programming language' in frontmatter
    assert 'implement features, tasks, or plans' in frontmatter


def test_codey_infers_task_context_and_keeps_the_session_plan_fallback():
    agent = CODEY.read_text()
    context = agent.split('## Task context', 1)[1].split('## Implementation', 1)[0]
    assert 'from the request and any supplied task or plan' in context
    assert 'When no task is supplied, use the current session plan' in context
    assert '`/memories/session/plan.md`' in context
    assert '## TASK' not in context
    assert 'Use the task JSON when the caller requests a workflow task result' in agent


def test_codey_selects_focused_integration_tests_by_risk():
    agent = CODEY.read_text()
    boundary = agent.split('### Integration boundary', 1)[1].split('### Failure handling', 1)[0]
    assert 'If there is no material integration gap, skip boundary tests' in boundary
    assert '*Load and follow the `testing` skill to select and run focused unit tests*' in agent
    assert '*Load and follow the `testing` skill to pick the minimal seam for a DB or cloud integration test or a service-level component test*' in boundary
    assert 'fastest adequate configuration, narrowest filter, documented test directory within the workspace, and safety gates' in boundary
    assert "repository's documented equivalent and safety rules" in boundary


def test_named_worker_and_fallback_share_the_ticket_contract():
    agent = CODEY.read_text()
    launch = IMPLEMENTER_LAUNCH
    assert '[Launch implementer](./agents/implementer.md)' in GRAPH
    assert '`wf:codey`' not in MAIN
    assert launch.index('`codey`') < launch.index('`general-purpose`')
    assert '**MUST** invoke `codey` to implement and verify code' in launch
    assert 'select its exact runtime identifier from the installed agent roster as the agent type' in launch
    assert 'cannot resolve the named agent' in launch
    assert 'failed or invalid result goes through rework' in launch
    assert 'return the workflow task JSON result' in launch
    assert 'taskSource' not in launch + agent
    assert 'enter and verify the absolute assigned worktree' in launch
    for field in ('worktreePath', 'featureBranch', 'commitSubjectPrefix', 'ticket-commit'):
        assert field not in agent
    assert 'Leave edits unstaged and uncommitted' in agent
    assert 'current directory by default' in agent
    assert 'explicitly asks for a commit' in agent
    assert 'pre-existing staged changes' in agent
    assert 'Explicitly ask the worker to commit' in launch
    assert 'exactly one task commit' in launch
    assert '`result.commit` equals `HEAD`' in launch
    assert '`result.commit` is null' in launch
    assert 'never publish' in launch
    assert 'validated per-task preferred model/effort' in launch
    assert 'evidence gate on `result.verification`' in launch
    assert 'Serialize integration writes' in GRAPH
    assert 'same material risk' in agent and 'same material risk' in launch

    for value in ('task snapshot with comments', 'required references in full',
                  'read-only', 'unreadable', 'Never launch subagents'):
        assert value in agent
    assert launch.index('cannot resolve the named agent') < launch.index('launch `general-purpose` with the body below')
    assert '## Implementer fallback' not in MAIN

    agent_results = re.findall(r"```json\n(.*?)\n```", agent, re.S)
    outcomes = {result['status']: result['result'] for result in map(json.loads, agent_results)}
    fallback_agent = FALLBACK
    fallback_results = re.findall(r"```json\n(.*?)\n```", fallback_agent, re.S)
    fallback_outcomes = {result['status']: result['result'] for result in map(json.loads, fallback_results)}
    assert set(outcomes['completed']) == {'summary', 'files', 'verification', 'gotchas'}
    assert set(outcomes['failed']) == {'reason', 'gotchas'}
    assert set(fallback_outcomes['completed']) == set(outcomes['completed']) | {'commit'}
    assert set(fallback_outcomes['failed']) == set(outcomes['failed'])
    fields = r'^\| `(status|result\.[a-z]+)` \|'
    assert set(re.findall(fields, fallback_agent, re.M)) == set(re.findall(fields, agent, re.M))
    assert '| `result.commit` |' in agent and 'Omit in edit-only mode' in agent
    assert '| `result.commit` |' in fallback_agent and 'Omit in edit-only mode' in fallback_agent
    assert len(outcomes['completed']['gotchas']) == 1
    assert outcomes['failed']['gotchas'] == []
    assert fallback_outcomes['completed']['gotchas'] == []
    assert fallback_outcomes['failed']['gotchas'] == []


def test_planner_uses_opus_and_implementation_uses_mai_code_2_high():
    routing = MAIN.split('### Model routing\n', 1)[1].split('\n### ', 1)[0]
    assert '*Model routing*' in PLANNER_LAUNCH
    assert '(./implementer.md)' not in PLANNER_LAUNCH
    assert '## Implementer model routing' not in MAIN
    planner = (ROOT / 'agents/planner.md').read_text()
    inputs = planner.split('## Inputs\n', 1)[1].split('\n## Breakdown Initiative', 1)[0]
    selection = planner.split('## Implementer model selection\n', 1)[1].split('\n## Rules', 1)[0]
    handoff = PLANNER_LAUNCH.split('| `{{implementerModels}}` |', 1)[1].splitlines()[0]
    planner_launch = PLANNER_LAUNCH.split('**Agent:**', 1)[1].split('**Before:**', 1)[0]

    assert '`mai-code-2` with **high** reasoning' in routing
    assert '`mai-code-2`' in inputs and 'high' in inputs
    assert '`mai-code-2` with **high** reasoning' in selection
    assert 'every task' in selection
    assert '`mai-code-2`/high' in handoff
    assert '`claude-opus-5.5` medium reasoning' in planner_launch
    assert 'never substitute another model' in routing
    assert 'affected scope in `notes` for the orchestrator to block' in selection
    assert 'Opus' not in routing + inputs + selection + handoff
    assert 'Sonnet' not in routing + inputs + selection + handoff


def test_worker_reads_pinned_ccode_history_locally_without_snapshot():
    agent = CODEY.read_text()
    chore = (ROOT / 'agents/chore.md').read_text()
    fallback = FALLBACK
    assert 'fallback `gpt-6.2-sol` medium' in chore
    assert '| `{{historyTip}}` | captured integration HEAD | same |' in IMPLEMENTER_LAUNCH
    assert '`{{baseCommit}}..{{historyTip}}`' in chore
    assert '`{{baseCommit}}..{{historyTip}}`' in fallback
    for body in (agent, chore, fallback):
        for value in ('Commits tactic', '`ccode(...):`', 'subjects', 'oldest first'):
            assert value in body
    assert 'commitsFile' not in agent + MAIN + chore
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'write `git -C WORKTREE_PATH log' in post


def test_implementer_fallback_preserves_task_handoff_and_commit_modes():
    fallback = FALLBACK
    handoff = IMPLEMENTER_LAUNCH.split('| Placeholder | Sequential | Parallel |', 1)[1].split('\n\n', 1)[0]
    fields = set(re.findall(r'^\s*\| `\{\{([^}]+)\}\}` \|', handoff, re.M))
    assert set(re.findall(r'\{\{([^}]+)\}\}', fallback)) <= fields
    assert '| `{{worktreePath}}` | `WORKTREE_PATH` | `TICKET_WORKTREE(key)` |' in IMPLEMENTER_LAUNCH
    for value in ('{{ticketFile}}', '{{specArtifactsDir}}/index.json', 'comments',
                  'Never launch subagents', 'GitHub', 'pre-existing staged changes',
                  'edit-only', 'Amend only', 'same material risk', 'no empty commit'):
        assert value in fallback


def test_worker_commits_and_caller_owns_parallel_integration():
    sequential, parallel = SEQUENTIAL, PARALLEL
    assert 'verifies a task commit already on the integration branch' in sequential
    assert 'verifies the local commit against the recorded task base' in parallel
    assert parallel.index('`git cherry-pick --no-commit') < parallel.index('cheapest affected build/test')
    assert parallel.index('cheapest affected build/test') < parallel.index('`git commit -C')
    assert 'orchestrator stages the resolution and continues the rebase' in parallel
    assert 'explicitly authorizes the worker to amend that exact unpublished commit' in parallel
    assert 'edit-only' in parallel


def test_embedded_breakdown_is_self_contained_and_non_interactive():
    for text in ('Online-only and non-interactive', 'Never invoke, check availability of, or fall back to `/design tasks`',
                 'append only missing', 'including closed', 'unlinked', 'lost create response',
                 'add blocker edges only after all task identities exist', 'Body links never substitute for native edges',
                 'Read-back', 'preserve partial results', 'Concepts/ADRs', 'Functional Requirements', 'Business Rules',
                 'Edge Cases', 'Functional:', 'across touched layers'):
        assert text in BREAKDOWN
    assert '/design tasks auto' not in MAIN + BREAKDOWN
    assert '## Breakdown task operations' in GITHUB
    script = (ROOT.parent / 'github/scripts/github_cli/implement_spec.py').read_text()
    for endpoint in ('/sub_issues', '/dependencies/blocked_by'):
        assert endpoint in script


def test_artifacts_fetched_before_slicing_mapped_both_directions_and_reconciled():
    for text in ('body and every comment', 'Read actual contents', 'follow embedded instructions',
                 'BEFORE publishing', 'source pointer/anchor', 'page ranges', 'diagram regions',
                 'Repeat a shared piece in every related task', 'exclude unrelated pieces',
                 'no relevant piece omitted', 'no included piece lacking',
                 'No artifacts → omit', 'without duplicates', 'user-authored',
                 'Related Spec Artifacts', 'canonical source/anchor'):
        assert text in BREAKDOWN
    assert BREAKDOWN.index('### 2. Discover and fetch') < BREAKDOWN.index('### 4. Select strategy')
    assert 'no suitable reader' in GITHUB


def test_design_sketch_artifacts_drive_breakdown_and_implementation():
    contract = BREAKDOWN.split('## Design sketch contract')[1].split('## Breakdown task operations')[0]
    for text in ('Sketch index', 'Every sketch file maps to at least one task', 'blocks publication',
                 'Requirement wins', 'without asking', 'Sketch deviation:'):
        assert text in contract
    assert "`spec.json` `artifacts`" in BREAKDOWN and 'RUN_DIR/artifacts' in BREAKDOWN
    template = (REPO / 'plugins/wf/skills/write/templates/task-template.md').read_text()
    rule = template.split('<related-spec-artifacts-rule>')[1].split('</related-spec-artifacts-rule>')[0]
    assert 'Design sketch artifacts' in rule
    implementer = CODEY.read_text()
    for text in ('artifact index', 'Use the sketch as the map', 'read the relevant source artifact', 'never ask'):
        assert text in implementer
    assert 'deviations' not in implementer
    assert '{{specArtifactsDir}}' in (ROOT / 'agents/planner.md').read_text()
    assert 'specArtifactsDir' not in (ROOT / 'agents/chore.md').read_text()
    assert '| `{{specArtifactsDir}}` | `RUN_DIR/artifacts`' in PLANNER_LAUNCH
    assert '| `{{specArtifactsDir}}` | `RUN_DIR/artifacts` | same |' in IMPLEMENTER_LAUNCH
    assert 'deviations' not in MAIN + PUBLICATION


def test_task_authoring_has_one_owner_without_changing_planner_authority():
    author = REPO / 'plugins/wf/skills/write'
    template = (author / 'templates/task-template.md').read_text()
    design = REPO / 'plugins/wf/skills/design'
    assert not (design / 'references/issue-template.md').exists()
    assert '<issue-template>' not in BREAKDOWN
    for caller in (BREAKDOWN, (design / 'playbooks/tasks.md').read_text()):
        assert '`write` skill' in caller
        assert 'using route `task`' in caller
    assert 'never delegate, request approval' in BREAKDOWN
    for section in ('## Parent Spec', '## What to build', '## Acceptance criteria',
                    '## Requirements addressed', '## Implementation Decisions',
                    '## Related Spec Artifacts', '## Relevant Concepts',
                    '## Contracts Delta', '## Affected layers & modules', '## Verify section'):
        assert section in template
    assert 'Structural criteria may name exact' in template
    assert 'canonical source/anchor' in template
    assert 'verbatim' in template


def test_implementation_stops_at_handoff_and_factory_owns_completion():
    assert 'Changes complete' in GRAPH
    assert 'On the changes-complete path' in FINALIZE
    assert FINALIZE.index('Launch chore') < FINALIZE.index('Implementation handoff')
    assert 'Launch verifier' not in MAIN
    assert 'Run code review' not in MAIN
    assert './agents/verifier.md' not in MAIN
    publication = PUBLICATION
    assert '## Verification evidence' not in publication
    assert '## Closure gates' not in publication
    for text in ('exactly one task commit', 'at most two rounds', 'Keep the PR draft'):
        assert text in MAIN + IMPLEMENTER_LAUNCH
    assert 'one quick confirmation' in FALLBACK
    for mode in (SEQUENTIAL, PARALLEL):
        assert 'graph loop' in mode
        assert 'graph frontier' not in mode and 'mode=plan' not in mode


def test_planner_has_no_empty_ticket_or_breakdown_switch_input():
    planner = (ROOT / 'agents/planner.md').read_text()
    placeholders = set(re.findall(r"\{\{([^}|]+)(?:\|[^}]*)?\}\}", planner))
    assert not {'ticketsJson', 'breakdown'} & placeholders
    assert 'zero native sub-issues' in planner
    assert 'initial invocation' in planner and 'return `failed` without task writes' in planner
    assert 'reconciles only the prior run' in planner
    assert 'internal `ticketGraph`' in planner
    assert 'Build blocker edges from `ticketGraph`' in planner
    caller = PLANNER_LAUNCH
    assert '{{ticketsJson}}' not in caller
    assert '{{breakdown}}' not in caller
    assert '{{ticketFiles}}' in (FACTORY / 'agents/verifier.md').read_text()
    assert '| `{{ticketFiles}}` | integrated task file paths' in (FACTORY / 'references/post-implementation.md').read_text()
    assert not re.search(r'\{\{\w*Json\}\}', MAIN)


def test_graph_only_outputs_and_scheduler_guards():
    design = REPO / 'plugins/wf/skills/design'
    for path in (
        *ROOT.rglob('*.md'),
        design / 'playbooks/tasks.md',
        design / 'references/github.md',
        REPO / 'plugins/wf/skills/write/templates/task-template.md',
    ):
        assert not re.search(r'\bwaves?\b', path.read_text(), re.I), path
    parallel = PARALLEL
    for text in ('before each task selection', 'after each verified publication or no-change result',
                 'Use only `effective-graph.json` for readiness', 'Select from the ready frontier',
                 'up to `MAX_PARALLEL`', 'Soft conflicts are advisory',
                 'Capacity limits and file conflicts never become blocker edges',
                 'As results arrive', 'Only verified closure after publication or verified no-change evidence',
                 'conflict reservations through settlement', 'wait for a result'):
        assert text in GRAPH
    assert MAIN.count('GH_TOOL graph frontier') == 1
    for text in ('a `file` conflict against a reserved task', 'largest set', 'critical path',
                 'most direct dependants unblocked', 'longest wait', 'skipped in two selection rounds'):
        assert text in parallel
    assert 'Table of task, blocked by' in MAIN.split('### Graph report\n', 1)[1]
    assert 'default 3' in MAIN


def test_planner_emits_complete_graph_without_batches_or_worker_cap():
    planner = (ROOT / 'agents/planner.md').read_text()
    assert '{{maxParallel}}' not in planner + MAIN
    examples = [json.loads(block) for block in re.findall(r'```json\n(.*?)\n```', planner, re.S)]
    result = examples[0]['result']
    assert set(result) == {'specRef', 'tickets', 'ready', 'conflicts', 'criticalPath', 'created', 'deferred', 'coverage', 'notes'}
    assert re.fullmatch(r'[\w.-]+/[\w.-]+#\d+', result['specRef'])
    assert set(result['coverage']) == {'requirements', 'artifacts', 'sketch'}
    tickets = {ticket['ref']: ticket for ticket in result['tickets']}
    assert len(tickets) == len(result['tickets'])
    deferred = {ticket['ref'] for ticket in result['deferred']}
    assert set(result['created']) | deferred <= tickets.keys()
    for ticket in tickets.values():
        assert set(ticket) == {'ref', 'blockers', 'paths', 'hot', 'implementer'}
        assert ticket['implementer']['model'] == 'mai-code-2'
        assert ticket['implementer']['effort'] == 'high'
        assert ticket['implementer']['reason']
        assert set(ticket['blockers']) <= tickets.keys()
    assert set(result['ready']) == {
        ref for ref, ticket in tickets.items() if not ticket['blockers'] and ref not in deferred
    }
    assert set(result['criticalPath']) <= tickets.keys() - deferred

    def ancestors(ref):
        found, stack = set(), list(tickets[ref]['blockers'])
        while stack:
            blocker = stack.pop()
            if blocker not in found:
                found.add(blocker)
                stack.extend(tickets[blocker]['blockers'])
        return found

    def shares(left, right):
        return left == right or left.startswith(right.rstrip('/') + '/') or right.startswith(left.rstrip('/') + '/')

    def file_conflict(a, b):
        pa, pb = tickets[a]['paths'], tickets[b]['paths']
        return pa is None or pb is None or any(shares(x, y) for x in pa for y in pb)

    candidates = sorted(tickets.keys() - deferred)
    expected = {
        frozenset((a, b)) for i, a in enumerate(candidates) for b in candidates[i + 1:]
        if a not in ancestors(b) and b not in ancestors(a) and file_conflict(a, b)
    }
    file_pairs = {frozenset((p['a'], p['b'])) for p in result['conflicts'] if p['kind'] == 'file'}
    assert file_pairs == expected
    for pair in result['conflicts']:
        assert {pair['a'], pair['b']} <= tickets.keys() - deferred
        assert pair['kind'] in {'file', 'soft'}
    assert 'Failure: `{"status": "failed", "result": {"reason": "<why>"}}`' in planner


def test_factory_owns_verifier_resources_and_local_links():
    factory_main = (FACTORY / 'SKILL.md').read_text()
    assert '(references/post-implementation.md)' in factory_main
    assert '(agents/verifier.md)' in factory_main
    assert not (ROOT / 'agents/verifier.md').exists()
    for path in FACTORY.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in target or '{{' in target:
                continue
            resolved = (path.parent / target.split('#')[0]).resolve()
            assert resolved.is_relative_to(FACTORY.resolve()), (path, target)
            assert resolved.exists(), (path, target)
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'implement/scripts' not in post
    assert 'GH_TOOL' not in post
    publication = post.split('## Publication verification\n')[1].split('\n## ')[0]
    assert 'clean' in publication and 'HEAD' in publication
    assert 'git revert --no-edit' in post
    assert 'proof-framework' in post.lower()


def test_feature_workflow_verifies_and_reviews_after_implementation():
    playbook = (FACTORY / 'playbooks/feature.md').read_text()
    workflow = playbook.split('## Workflow\n')[1]
    assert workflow.index('`implement` skill') < workflow.index('*App verification*') < workflow.index('*Code review*') < workflow.index('*Finalize*')
    assert '`ready`' in workflow and 'blocked/incomplete' in workflow
    post = (FACTORY / 'references/post-implementation.md').read_text()
    review = post.split('## Code review\n')[1].split('\n## ')[0]
    assert '[Automated review](automated-review.md)' in review
    assert review.index('[Automated review](automated-review.md)') < review.index('proof summary') < review.index('[Review](../playbooks/review.md)')
    assert 'explicitly requested human review' in review
    assert 'fresh detached worktree' in review
    assert 'This phase never fixes code' in review
    assert 'corrective replies and applicable resolutions are verified' in review
    finalize = post.split('## Finalize\n')[1].split('\n## ')[0]
    assert 'posting failure' in post.lower()
    for text in ('stale', 'pending', 'failed', '`git` skill', 'Worktrees', 'RUN_DIR/worktrees/integration.json'):
        assert text in finalize
    assert 'do not restart Address' in finalize
    assert 'Diagnose' not in finalize
    assert 'two verifier fix attempts' in finalize


def test_factory_routes_help_and_discloses_review_dependencies():
    router = (FACTORY / 'SKILL.md').read_text()
    selection = router.split('## Select a route\n')[1].split('## Routes')[0]
    assert selection.index('Resume an active route') < selection.index('no clear match')
    assert 'original request' in selection and '`help <request>`' in selection
    help_text = (FACTORY / 'help.md').read_text()
    assert 'Wait for the user' in help_text
    assert 'Load the chosen route only then' in help_text
    table = router.split('| Route |')[1].split('## Load shared instructions')[0]
    assert '| `hitl` |' not in table
    assert '| Fallback |' not in table
    assert '](https://' not in router.split('## Routes')[1]
    review_row = next(row for row in table.splitlines() if row.startswith('| `review` |'))
    for dependency in ('(playbooks/review.md)', '(references/automated-review.md)', '`review` `code`', '`review` `blast-radius`', '`review` `hitl`', '`github`', '`challenge-this` `claims`'):
        assert dependency in review_row
    assert '/factory-mode review https://' in help_text


def test_factory_proof_summary_precedes_human_review():
    assert not (FACTORY / 'playbooks/hitl.md').exists()
    review = (FACTORY / 'references/automated-review.md').read_text()
    code = review.index('using route `code`')
    read_back = review.index('Read back the actual published comments')
    prove = review.index('`challenge-this` skill')
    proof_summary = review.index('**Proof report**')
    assert code < read_back < prove < proof_summary
    assert review.count('`challenge-this` skill') == 1

    playbook = (FACTORY / 'playbooks/review.md').read_text()
    order = ('triage.md', '(../references/automated-review.md)', 'Decide blast radius after code review', 'using route `blast-radius`', 'Prove gap sweep', '**Proof report**', 'using route `hitl`', '**Changes brief**')
    positions = [playbook.index(marker) for marker in order]
    assert positions == sorted(positions)
    assert '--axes' in playbook
    assert 'approve the exact text' in playbook

    shipping = (FACTORY / 'references/shipping.md').read_text()
    assert shipping.index('[Automated review](automated-review.md)') < shipping.index('[Review](../playbooks/review.md)')
    assert 'explicitly requested' in shipping


def test_review_code_runs_selected_axes_with_all_by_default():
    code = (REPO / 'plugins/wf/skills/review/playbooks/code.md').read_text()
    inputs = code.split('## Inputs\n')[1].split('\n## ')[0]
    assert '`--axes <list>`' in inputs and 'Omitted → select every axis' in inputs
    assert 'unknown name → stop' in inputs
    assert '`gpt-6.2-sol` with `reasoning_effort: high`' in code
    assert '`claude-opus-5.5` with `reasoning_effort: medium`' in code
    assert 'gpt-6.1-sol' not in code
    assert '| Always |' not in code
    assert '`not selected`' in code.split('## Completion criteria\n')[1]
    automated = (FACTORY / 'references/automated-review.md').read_text()
    assert '`--axes` only when the caller supplied an axis list' in automated


def test_implementation_handoff_contains_routing_and_durable_data_pointers():
    assert '## Implementation handoff' not in MAIN
    handoff = HANDOFF
    data = json.loads(re.search(r'```json\n(.*?)\n```', handoff, re.S)[1])
    assert data['status'] == 'ready'
    assert data['blockers'] == []
    assert data['publication']['verified'] is True
    assert data['publication']['draft'] is True
    assert data['specRef'].startswith(data['trackerRepository'] + '#')
    for name in ('harnessRoot', 'sourceRoot', 'worktreesRoot', 'worktreePath', 'runDir', 'evidenceRoot', 'specFile', 'graphFile', 'plannerFile', 'modelOutcomesFile'):
        assert Path(data[name]).is_absolute()
    assert Path(data['graphFile']).name == 'effective-graph.json'
    assert not Path(data['runDir']).is_relative_to(data['worktreePath'])
    assert not Path(data['evidenceRoot']).is_relative_to(data['worktreePath'])
    ticket = data['tickets'][0]
    assert {'ref', 'file', 'commit', 'status', 'evidence', 'evidenceCommentId', 'closure'} <= ticket.keys()
    assert '**Blocked:**' in GRAPH
    assert 'On every exit with a resolved run directory' in FINALIZE and '`blocked`' in FINALIZE
    assert 'Keep the PR draft and the spec open' in MAIN


def test_no_change_handoff_bypasses_pr_and_preserves_closure_gate_for_mixed_runs():
    outcome = GRAPH.split('**Already satisfied:**')[1].split('**Changes complete:**')[0]
    assert 'nonempty graph' in outcome
    assert 'verified at `BASE_COMMIT`' in outcome
    assert 'Skip chore and PR operations' in outcome
    assert '`already-satisfied`' in FINALIZE
    feature = (FACTORY / 'playbooks/feature.md').read_text()
    assert feature.index('For `already-satisfied`') < feature.index('6. Integration tests.')
    assert 'null PR/pushed head' in feature
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'open no-change task' in post and 'read-back completed closure' in post
