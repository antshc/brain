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


def launch_section(role):
    return (ROOT / f'agents/{role}.md').read_text().split('\n# Reference loading', 1)[0]


PLANNER_LAUNCH = launch_section('planner')
IMPLEMENTER_LAUNCH = launch_section('implementer')
GITHUB = '\n'.join((ROOT / path).read_text() for path in ('SKILL.md', 'references/github.md', 'references/publication.md', 'references/breakdown.md'))


def test_exact_layout_and_local_links():
    assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts} == {
        'SKILL.md', *(f'agents/{role}.md' for role in ('planner', 'chore', 'implementer')),
        *(f'references/{name}.md' for name in ('breakdown', 'sequential', 'parallel', 'github', 'worktrees', 'publication')),
    }
    for path in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in target or '{{' in target or target.startswith('docs/'):
                continue
            assert (path.parent / target.split('#')[0]).exists(), (path, target)


def test_input_detection_modes_and_read_only_existing_graph_analysis():
    workflow = MAIN.split('## Workflow')[1].split('## Subagent launch contract')[0]
    assert workflow.index('Detect input type') < workflow.index('prepare input')
    assert 'mode=plan' not in MAIN
    assert 'Validate `mode` and `MAX_PARALLEL` before creating any branch or worktree' in workflow
    assert '`sequential` (default, recommended) | `parallel` (experimental' in MAIN
    spec_branch = workflow.split('→ B:')[1].split('→ Unsupported')[0]
    assert 'Existing sub-issues' in spec_branch
    assert '`analyze` mode' in spec_branch
    assert '**MUST NOT** create tasks' in spec_branch
    assert 'Zero sub-issues' in spec_branch
    assert '(./references/sequential.md#sequential-implementation)' in MAIN
    assert '(./references/parallel.md#parallel-implementation)' in MAIN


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
    ('chore', 'chore', ('github',)),
    ('implementer', 'implement', ()),
])
def test_agent_migration_and_absolute_load_contract(role, old, required):
    owner = FACTORY if role == 'verifier' else ROOT
    body = (owner / f'agents/{role}.md').read_text()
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
    handoff = MAIN.split('## Subagent launch contract')[1]
    assert 'REFERENCES_ROOT/breakdown.md' in handoff
    assert 'REFERENCES_ROOT/github.md' in handoff
    assert '## GitHub operations' not in MAIN
    for role in ('planner', 'chore', 'implementer'):
        assert f'(./agents/{role}.md)' in MAIN
    for phrase in ('`AGENTS_ROOT=<skill base directory>/agents`', 'before changing into a worktree',
                   'never from caller CWD', 'every `.md` file under `REFERENCES_ROOT`', 'absolute `requiredReferences`',
                   'they never create subagents', 'as absolute paths'):
        assert phrase in handoff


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
    assert 'load [implementer.md](./agents/implementer.md) if not loaded and follow its *Launch implementer*' in MAIN
    assert '`wf:codey`' not in MAIN
    assert launch.index('`codey`') < launch.index('`general-purpose`')
    assert '**MUST** invoke `codey` to implement and verify code' in launch
    assert 'select its exact runtime identifier from the installed agent roster as the agent type' in launch
    assert 'Mentioning its name or model in a prompt is not an agent invocation' in launch
    assert 'cannot resolve the named agent' in launch
    assert 'failed or invalid result goes through rework' in launch
    assert 'return the workflow task JSON result' in launch
    for mode in ('sequential', 'parallel'):
        assert '*Launch implementer*' in (ROOT / f'references/{mode}.md').read_text()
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
    assert 'Integrate verified commits' in MAIN
    assert 'same material risk' in agent and 'same material risk' in launch

    for value in ('task snapshot with comments', 'required references in full',
                  'read-only', 'unreadable', 'Never launch subagents'):
        assert value in agent
    assert 'fallback: launch `general-purpose` with the filled agent body below' in launch
    assert '## Implementer fallback' not in MAIN

    agent_results = re.findall(r"```json\n(.*?)\n```", agent, re.S)
    outcomes = {result['status']: result['result'] for result in map(json.loads, agent_results)}
    fallback_agent = (ROOT / 'agents/implementer.md').read_text()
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
    routing = IMPLEMENTER_LAUNCH.split('## Implementer model routing\n', 1)[1]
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
    assert '`claude-opus-5.5` high reasoning' in planner_launch
    assert 'never substitute another model' in routing
    assert 'affected scope in `notes` for the orchestrator to block' in selection
    assert 'Opus' not in routing + inputs + selection + handoff
    assert 'Sonnet' not in routing + inputs + selection + handoff


def test_worker_reads_pinned_ccode_history_locally_without_snapshot():
    agent = CODEY.read_text()
    chore = (ROOT / 'agents/chore.md').read_text()
    fallback = (ROOT / 'agents/implementer.md').read_text()
    assert '| `historyTip` | captured integration HEAD | same |' in IMPLEMENTER_LAUNCH
    assert '`{{baseCommit}}..{{historyTip}}`' in chore
    assert '`{{baseCommit}}..{{historyTip}}`' in fallback
    for body in (agent, chore, fallback):
        for value in ('Commits tactic', '`ccode(...):`', 'subjects', 'oldest first'):
            assert value in body
    assert 'commitsFile' not in agent + MAIN + chore
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'write `git -C WORKTREE_PATH log' in post


def test_implementer_fallback_preserves_task_handoff_and_commit_modes():
    fallback = (ROOT / 'agents/implementer.md').read_text()
    handoff = IMPLEMENTER_LAUNCH.split('| Handoff field | Sequential | Parallel |', 1)[1].split('\n\n', 1)[0]
    fields = set(re.findall(r'^\s*\| `([^`]+)` \|', handoff, re.M))
    assert set(re.findall(r'\{\{([^}]+)\}\}', fallback)) <= fields
    assert '| `worktreePath` | `WORKTREE_PATH` | `TICKET_WORKTREE(key)` |' in IMPLEMENTER_LAUNCH
    for value in ('{{ticketFile}}', '{{specArtifactsDir}}/index.json', 'comments',
                  'Never launch subagents', 'GitHub', 'pre-existing staged changes',
                  'edit-only', 'Amend only', 'same material risk', 'no empty commit'):
        assert value in fallback


def test_worker_commits_and_caller_owns_parallel_integration():
    sequential = (ROOT / 'references/sequential.md').read_text()
    parallel = (ROOT / 'references/parallel.md').read_text()
    assert "worker's local task commit" in sequential
    assert "worker's local task commit" in parallel
    assert 'orchestrator applies `git cherry-pick --no-commit' in parallel
    assert parallel.index('build/test on the tentative application') < parallel.index('uses `git commit -C')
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
    assert '| `specArtifactsDir` | `RUN_DIR/artifacts` | same |' in IMPLEMENTER_LAUNCH
    assert 'deviations' not in MAIN + (ROOT / 'references/publication.md').read_text()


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
    workflow = MAIN.split('## Workflow')[1].split('## Subagent launch contract')[0]
    assert workflow.index('6. **Frontier check.**') < workflow.index('7. **Launch chore.**')
    assert 'Launch verifier' not in workflow
    assert 'Run code review' not in workflow
    assert './agents/verifier.md' not in MAIN
    assert 'handoff' in workflow.lower()
    publication = (ROOT / 'references/publication.md').read_text()
    assert '## Verification evidence' not in publication
    assert '## Closure gates' not in publication
    for text in ('exactly one task commit', 'at most two rounds', 'PR stays draft'):
        assert text in MAIN + IMPLEMENTER_LAUNCH
    assert 'one quick confirmation' in (ROOT / 'agents/implementer.md').read_text()
    parallel = (ROOT / 'references/parallel.md').read_text()
    assert 'no `conflicts`, paths `-`' not in parallel
    assert '*Effective graph*' in parallel
    assert '`soft` conflicts never block a launch' in parallel
    assert 'mode=plan' not in parallel
    for path in (ROOT / 'references').glob('*.md'):
        assert not re.search(r'\]\(\./[a-z-]+\.md', path.read_text()), path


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
    parallel = (ROOT / 'references/parallel.md').read_text()
    for text in ('fewer than `MAX_PARALLEL`', 'blockers verified by the effective frontier',
                 'has no `file` conflict with an in-flight task',
                 'without waiting for unrelated in-flight tasks',
                 'after each validated integration', 'while B still runs',
                 'A finished worker alone does not satisfy its dependants',
                 'No task ready but workers in flight',
                 'Keep a completed worker', 'until its integration settles'):
        assert text in parallel
    assert 'schedule' not in MAIN + parallel
    assert 'Table of task, blocked by' in MAIN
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
    assert '| Always |' not in code
    assert '`not selected`' in code.split('## Completion criteria\n')[1]
    automated = (FACTORY / 'references/automated-review.md').read_text()
    assert '`--axes` only when the caller supplied an axis list' in automated


def test_implementation_handoff_contains_routing_and_durable_data_pointers():
    assert '## Implementation handoff' not in MAIN
    handoff = (ROOT / 'references/publication.md').read_text().split('## Implementation handoff\n')[1].split('\n## ')[0]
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
    frontier = MAIN.split('6. **Frontier check.**')[1].split('7. **Launch chore.**')[0]
    assert 'blocked' in frontier and 'handoff' in frontier.lower()
    assert 'keep the spec open' in MAIN


def test_no_change_handoff_bypasses_pr_and_preserves_closure_gate_for_mixed_runs():
    frontier = MAIN.split('6. **Frontier check.**')[1].split('7. **Launch chore.**')[0]
    assert '`already-satisfied`' in frontier
    assert 'verified on `BASE_COMMIT`' in frontier
    assert 'without chore or PR operations' in frontier
    feature = (FACTORY / 'playbooks/feature.md').read_text()
    assert feature.index('For `already-satisfied`') < feature.index('6. Integration tests.')
    assert 'null PR/pushed head' in feature
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'open no-change task' in post and 'read-back completed closure' in post
