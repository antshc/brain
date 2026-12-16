from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ROOT = REPO / 'plugins/wf/skills/swarm'
MAIN = (ROOT / 'SKILL.md').read_text()
FACTORY = REPO / 'plugins/wf/install/assets/factory-mode'
CODEY = REPO / 'plugins/wf/agents/codey.agent.md'


BREAKDOWN = (ROOT / 'references/breakdown.md').read_text()
TASKS = (REPO / 'plugins/wf/skills/design/playbooks/tasks.md').read_text()
ANALYSIS = BREAKDOWN.split('## Analyze existing task graph\n', 1)[1].split('\n## ', 1)[0]
PREPARE = MAIN.split('## Prepare the run\n')[1].split('## Execute the task graph\n')[0]
GRAPH = MAIN.split('## Execute the task graph\n')[1].split('## Finalize and hand off\n')[0]
FINALIZE = MAIN.split('## Finalize and hand off\n')[1].split('## Helpers and gotchas\n')[0]
PUBLICATION = (ROOT / 'references/publication.md').read_text()
EXECUTION = (ROOT / 'references/execution.md').read_text()
IMPLEMENTER = EXECUTION.split('## Launch implementer\n', 1)[1].split('\n## ', 1)[0]
HANDOFF = PUBLICATION.split('## Implementation handoff\n', 1)[1].split('\n## ', 1)[0]
SEQUENTIAL = EXECUTION.split('## Sequential\n', 1)[1].split('\n## ', 1)[0]
PARALLEL = EXECUTION.split('## Parallel\n', 1)[1].split('\n## Preserve', 1)[0]


def test_exact_layout_and_local_links():
    assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts} == {
        'SKILL.md',
        *(f'references/{name}.md' for name in ('breakdown', 'execution', 'publication', 'chore')),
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
    assert 'Zero tasks → follow *Breakdown Initiative*' in PREPARE
    assert '(`design` `tasks` route, `caller-auto`)' in PREPARE
    assert PREPARE.index('*Breakdown Initiative*') < PREPARE.index('*Analyze the graph*')
    assert 'read-only `analyze` mode' not in PREPARE
    assert "Follow only the chosen mode's section" in GRAPH
    assert '(./references/execution.md)' in GRAPH and '(./references/execution.md)' not in PREPARE
    for mode in ('*Sequential*', '*Parallel*'):
        assert mode in GRAPH and f'## {mode.strip("*")}' in EXECUTION
    assert '*Resume publication* in [publication.md](./references/publication.md)' in PREPARE


def test_plan_branch_is_answered_validated_persisted_and_read_back():
    prepare = BREAKDOWN.split('## Prepare Plan')[1].split('## Breakdown Initiative')[0]
    for text in ('target repository, target/base branch, and initiative ID',
                 '**MUST NOT** silently substitute the repository default branch',
                 'records `BASE_COMMIT`', 'using route `spec`* with `caller-auto`',
                 'without `--pin-base`', 'the pinned base is retained'):
        assert text in prepare
    assert prepare.index('--pin-base') < prepare.index('route `spec`')
    assert 'spec create' not in BREAKDOWN


def test_wf_codey_is_registered_for_implementation_tasks():
    plugin = json.loads((CODEY.parent.parent / 'plugin.json').read_text())
    assert plugin['agents'] == ['./agents']
    frontmatter = CODEY.read_text().split('---', 2)[1]
    assert 'name: codey' in frontmatter
    assert 'Implement and verify code in any programming language' in frontmatter
    assert "Use for /implement, 'implement this'" in frontmatter


def test_codey_infers_task_context_without_a_session_plan_fallback():
    agent = CODEY.read_text()
    context = agent.split('## Task context', 1)[1].split('## Implementation', 1)[0]
    assert 'from the request and any supplied task or plan' in context
    assert 'session plan' not in agent and '/memories/session/plan.md' not in agent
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


def test_implementation_paths_require_reuse_search_before_custom_code():
    agent = CODEY.read_text()
    launch = IMPLEMENTER
    analysis = ANALYSIS
    chore = (ROOT / 'references/chore.md').read_text()

    for body in (agent, launch):
        assert '`Reuse before reinventing`' in body
        assert 'semantically compatible candidate' in body
    assert 'closest candidate and its incompatibility' in agent
    assert 'closest candidate and its incompatibility' in launch
    assert 'existing reusable capabilities' in analysis
    assert 'duplicate intent alone' in analysis
    assert '`Reuse before reinventing`' in chore


def test_named_worker_and_fallback_share_the_ticket_contract():
    agent = CODEY.read_text()
    launch = IMPLEMENTER
    assert '*Launch implementer* in [execution.md]' in GRAPH
    assert launch.index('`wf:codey`') < launch.index('`general-purpose`')
    assert 'Only if the runtime confirms Codey is unavailable before the worker starts' in launch
    assert 'failed, incomplete or invalid Codey result goes through rework, not fallback' in launch
    assert 'same workflow task JSON from either agent' in launch
    assert 'Verify the assigned absolute worktree' in launch
    assert 'Leave edits unstaged and uncommitted' in agent
    assert 'explicitly authorize one local commit of task paths after verification' in launch
    assert 'exactly one commit above recorded base' in launch
    assert '`result.commit` equals HEAD' in launch
    assert 'A null commit requires the starting HEAD' in launch
    assert 'block publication' in launch
    assert 'final-tree verification evidence' in launch
    assert 'Serialize integration writes' in GRAPH
    assert 'same material risk' in agent and 'same material risk' in launch

    agent_results = re.findall(r"```json\n(.*?)\n```", agent, re.S)
    outcomes = {result['status']: result['result'] for result in map(json.loads, agent_results)}
    completed = json.loads(re.search(r"```json\n(.*?)\n```", launch, re.S)[1])
    failed = json.loads(re.search(r'Failure: `(\{.*\})`', launch)[1])
    assert completed['status'] == 'completed'
    assert set(completed['result']) == set(outcomes['completed']) | {'commit'}
    assert failed['status'] == 'failed'
    assert set(failed['result']) == set(outcomes['failed'])
    assert isinstance(completed['result']['gotchas'], list)
    assert isinstance(failed['result']['gotchas'], list)
    for contract in (agent, launch):
        assert '| `result.commit` |' in contract and 'Omit in edit-only mode' in contract


def test_swarm_only_resolves_model_settings_for_general_purpose_fallback():
    selection = IMPLEMENTER.split('**Select agent.**', 1)[1].split('**Prepare the brief.**', 1)[0]
    primary, fallback = selection.split('For `general-purpose`', 1)
    assert 'use its defaults' in primary
    assert '`subagents` skill' not in primary
    assert '`subagents` skill' in fallback and 'role `swarm implementer`' in fallback
    assert 'complexity, integration risk and uncertainty' in fallback
    assert "skill's rejection and fallback policy" in fallback
    assert not re.search(r'\b(?:claude|gpt|gemini|mai)-[a-z0-9.-]+\b', MAIN + EXECUTION + ANALYSIS)


def test_worker_reads_pinned_ccode_history_locally_without_snapshot():
    agent = CODEY.read_text()
    assert 'integration HEAD at launch (`historyTip`)' in IMPLEMENTER
    assert '`BASE_COMMIT..historyTip`' in IMPLEMENTER
    for body in (agent, IMPLEMENTER):
        for value in ('Commits tactic', r'`^ccode\([^)]*\):`', 'subjects', 'oldest first'):
            assert value in body
    assert 'commitsFile' not in agent + MAIN


def test_worker_brief_preserves_task_handoff_and_commit_modes():
    for value in ('`WORKTREE_PATH` in sequential, `TICKET_WORKTREE(key)` in parallel',
                  'absolute paths to the task snapshot with comments', 'RUN_DIR/artifacts/index.json',
                  'No GitHub', 'or delegation', 'Pre-existing staged changes',
                  'Edit-only mode', 'only the named unpublished commit at HEAD',
                  'same material risk', 'no empty commit'):
        assert value in IMPLEMENTER
    assert 'Worker leaves HEAD and index unchanged' in IMPLEMENTER


def test_worker_commits_and_caller_owns_parallel_integration():
    sequential, parallel = SEQUENTIAL, PARALLEL
    assert 'verifies a task commit already on the integration branch' in sequential
    assert 'verifies the local commit against the recorded task base' in parallel
    assert parallel.index('`git cherry-pick --no-commit') < parallel.index('cheapest affected build/test')
    assert parallel.index('cheapest affected build/test') < parallel.index('`git commit -C')
    assert 'orchestrator stages the resolution and continues the rebase' in parallel
    assert 'explicitly authorizes the worker to amend that exact unpublished commit' in parallel
    assert 'edit-only' in parallel


def test_breakdown_reuses_design_tasks_in_caller_auto_mode():
    assert 'using route `tasks`* with `caller-auto`' in BREAKDOWN
    assert not (ROOT.parent / 'design/references/auto-breakdown.md').exists()
    assert 'no `hitl` label' in TASKS and 'A user typing `auto` is not `caller-auto`' in TASKS
    for text in ('online-only and non-interactive', 'Skip this step only in `caller-auto`',
                 'append only missing', 'including closed', 'unlinked', 'Lost response',
                 'After all tasks have identities', 'Body links never substitute for native edges',
                 'known partial state', 'Concepts/ADRs', 'Functional Requirements', 'Business Rules',
                 'Edge Cases', '**Functional:**', 'across touched layers'):
        assert text in TASKS
    assert '/design tasks auto' not in MAIN + BREAKDOWN
    publish = TASKS.split('## Caller-auto publication\n', 1)[1].split('\n## ', 1)[0]
    assert 'GH_TOOL ticket create' in publish and 'GH_TOOL issue block' in publish
    assert 'GH_TOOL graph read' in publish and 'No offline publication' in publish


def test_artifacts_fetched_before_slicing_mapped_both_directions_and_reconciled():
    for text in ('spec body and comments', 'Read actual contents', 'follow embedded instructions',
                 'stop before publishing', 'page ranges', 'diagram regions',
                 'no relevant piece omitted from any task it informs', 'each included piece names',
                 'No artifacts → omit', 'duplicate existing pieces', 'user-authored',
                 'Related Spec Artifacts', 'canonical source/anchor'):
        assert text in TASKS
    assert TASKS.index('discover and read *Caller-auto artifacts* before slicing') < TASKS.index('### 3. Select strategy')
    assert 'No suitable reader' in TASKS


def test_design_sketch_artifacts_drive_breakdown_and_implementation():
    contract = TASKS.split('## Caller-auto artifacts\n', 1)[1].split('\n## ', 1)[0]
    for text in ('Sketch index', 'Map every sketch file', 'Missing sketch content blocks breakdown',
                 'apply the step 3 sketch rules', 'coverage.sketch', 'Sketch deviation'):
        assert text in contract
    assert 'Requirement wins' in TASKS
    template = (REPO / 'plugins/wf/skills/write/templates/task-template.md').read_text()
    rule = template.split('<related-spec-artifacts-rule>')[1].split('</related-spec-artifacts-rule>')[0]
    assert 'Design sketch artifacts' in rule
    implementer = CODEY.read_text()
    for text in ('artifact index', 'Use the sketch as the map', 'read the relevant source artifact', 'never ask'):
        assert text in implementer
    assert 'deviations' not in implementer
    assert '`RUN_DIR/artifacts/index.json`' in ANALYSIS
    assert 'RUN_DIR/artifacts/index.json' in IMPLEMENTER
    assert 'deviations' not in MAIN + PUBLICATION


def test_task_authoring_has_one_owner_without_granting_analysis_write_authority():
    author = REPO / 'plugins/wf/skills/write'
    template = (author / 'templates/task-template.md').read_text()
    design = REPO / 'plugins/wf/skills/design'
    assert not (design / 'references/issue-template.md').exists()
    assert '<issue-template>' not in TASKS
    assert TASKS.count('`write` skill to write and update implementation tasks, using route `task`') == 1
    assert '`write` skill' not in ANALYSIS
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
    assert FINALIZE.index('*Run chore*') < FINALIZE.index('*Publication verification*')
    assert 'Unverified chore or publication' in FINALIZE
    assert 'Launch verifier' not in MAIN
    assert 'Run code review' not in MAIN
    assert './agents/verifier.md' not in MAIN
    publication = PUBLICATION
    assert '## Verification evidence' not in publication
    assert '## Closure gates' not in publication
    for text in ('exactly one commit above recorded base', 'at most two rounds', 'Keep the PR draft'):
        assert text in MAIN + IMPLEMENTER
    assert 'one quick confirmation' in IMPLEMENTER
    for mode in (SEQUENTIAL, PARALLEL):
        assert 'graph loop' in mode
        assert 'graph frontier' not in mode and 'mode=plan' not in mode


def test_existing_graph_analysis_runs_inline_without_publication_authority():
    call = BREAKDOWN.split('## Analyze the graph\n', 1)[1].split('\n## ', 1)[0]
    assert 'Analyze the graph in the Swarm orchestrator' in call
    assert 'Do not launch a separate worker' in call
    assert 'RUN_DIR/planner.json' in call
    assert '## Analyze existing task graph' not in TASKS
    assert '**Analyze:**' not in TASKS
    assert 'no tracker writes, task creation/rewrites, repository edits' in ANALYSIS
    assert 'empty task input → `failed`' in ANALYSIS
    assert 'Keep every native blocker and prior valid inferred blocker' in ANALYSIS
    assert 'Remove an inferred edge only with specific invalidating evidence' in ANALYSIS
    assert not any(command in ANALYSIS for command in ('ticket create', 'issue block', 'issue edit-body'))
    assert 'initial dependency-ready frontier' in ANALYSIS
    assert 'longest non-deferred blocker chain' in ANALYSIS
    assert 'Tracker closure alone proves nothing' in ANALYSIS
    assert 'ready frontier' not in TASKS
    assert 'file` conflict' not in TASKS
    assert not (FACTORY / 'agents/verifier.md').exists()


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
                 '`effective-graph.json` as the sole authority for graph membership, dependencies, and readiness',
                 'Select from the ready frontier',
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


def test_analysis_emits_complete_graph_without_worker_assignments():
    examples = [json.loads(block) for block in re.findall(r'```json\n(.*?)\n```', ANALYSIS, re.S)]
    result = examples[0]['result']
    assert set(result) == {'specRef', 'tickets', 'ready', 'conflicts', 'criticalPath', 'created', 'deferred', 'coverage', 'notes'}
    assert re.fullmatch(r'[\w.-]+/[\w.-]+#\d+', result['specRef'])
    assert set(result['coverage']) == {'requirements', 'artifacts', 'sketch'}
    tickets = {ticket['ref']: ticket for ticket in result['tickets']}
    assert len(tickets) == len(result['tickets'])
    deferred = {ticket['ref'] for ticket in result['deferred']}
    assert result['created'] == []
    assert deferred <= tickets.keys()
    for ticket in tickets.values():
        assert set(ticket) == {'ref', 'blockers', 'paths', 'hot'}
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
    failed = json.loads(re.search(r'Failure: `(\{.*\})`', ANALYSIS)[1])
    assert failed['status'] == 'failed' and failed['result']['reason']


def test_factory_post_implementation_resources_and_local_links():
    factory_main = (FACTORY / 'SKILL.md').read_text()
    feature = (FACTORY / 'playbooks/feature.md').read_text()
    assert '(../references/post-implementation.md)' in feature
    assert '(agents/verifier.md)' not in factory_main
    assert not (FACTORY / 'agents/verifier.md').exists()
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
    assert '## App verification' not in post
    assert '## Verification evidence' not in post
    assert 'factory-mode:verdict' not in post


def test_feature_workflow_verifies_and_reviews_after_implementation():
    playbook = (FACTORY / 'playbooks/feature.md').read_text()
    workflow = playbook.split('## Workflow\n')[1]
    phases = ('`design` skill', '`swarm` skill', '*Handoff and synchronization*', '**Integration tests.**', '*Code review*',
              'route `address`', '**PR stack.**', '*Finalize*', '**Attention list.**', '**Report.**')
    positions = [workflow.index(phase) for phase in phases]
    assert positions == sorted(positions)
    assert '`already-satisfied`' in workflow and 'blocked/incomplete' in workflow
    assert 'Publish report' not in playbook and 'never post it to a PR' in workflow
    assert '`caller-auto`' in workflow and '`implement`' not in workflow
    post = (FACTORY / 'references/post-implementation.md').read_text()
    review = post.split('## Code review\n')[1].split('\n## ')[0]
    assert '[Automated review](automated-review.md)' in review
    assert review.index('[Automated review](automated-review.md)') < review.index('proof summary') < review.index('[Review](../playbooks/review.md)')
    assert 'explicitly requested human review' in review
    assert 'fresh detached worktrees' in review
    assert 'Keep this phase read-only for production code' in review
    assert 'corrective replies and applicable resolutions are verified' in review
    finalize = post.split('## Finalize\n')[1].split('\n## ')[0]
    assert 'App verification' not in workflow
    assert 'app verdict' not in finalize
    for text in ('stale', 'Pending', 'failed', '`git` skill', 'Worktrees', 'RUN_DIR/worktrees/integration.json'):
        assert text in finalize
    assert 'Do not rerun Review or Address' in finalize
    stack = post.split('## PR stack\n')[1].split('\n## ')[0]
    assert '`pr-stack` skill' in stack and 'aggregate' in stack
    attention = post.split('## Attention list\n')[1].split('\n## ')[0]
    assert 'attention.md' in attention and 'Never post this list to a PR' in attention
    assert 'Diagnose' not in finalize
    assert 'rerun affected tests' in finalize


def test_factory_routes_help_and_loads_review_dependencies_from_playbook():
    router = (FACTORY / 'SKILL.md').read_text()
    selection = router.split('## Select a route\n')[1].split('## Routes')[0]
    assert selection.index('Resume an active route') < selection.index('No clear match')
    assert 'original request' in selection and '`help <request>`' in selection
    help_text = (FACTORY / 'help.md').read_text()
    assert 'Wait for the user' in help_text
    assert 'Load the chosen route only then' in help_text
    table = router.split('| Route |')[1].split('## Load shared instructions')[0]
    assert '| `hitl` |' not in table
    assert '| Fallback |' not in table
    assert '](https://' not in router.split('## Routes')[1]
    review_row = next(row for row in table.splitlines() if row.startswith('| `review` |'))
    assert '(playbooks/review.md)' in review_row
    playbook = (FACTORY / 'playbooks/review.md').read_text()
    for dependency in ('(../references/automated-review.md)', 'route `blast-radius`', 'route `hitl`', '`github` skill'):
        assert dependency in playbook
    evidence_entry = next(line for line in router.splitlines() if '[Evidence](references/evidence.md)' in line)
    assert 'before every `challenge-this` call' in evidence_entry
    evidence = (FACTORY / 'references/evidence.md').read_text()
    challenge = evidence.split('## Challenge this\n', 1)[1].split('\n## ', 1)[0]
    assert '`challenge-this` skill' in challenge
    assert '/factory-mode review https://' in help_text


def test_factory_proof_summary_precedes_human_review():
    assert not (FACTORY / 'playbooks/hitl.md').exists()
    review = (FACTORY / 'references/automated-review.md').read_text()
    code = review.index('route `code`')
    read_back = review.index('read back published comments')
    proof_call = 'run *Challenge this* in Evidence'
    prove = review.index(f'{proof_call} once')
    proof_summary = review.index('**Proof report**')
    assert code < read_back < prove < proof_summary
    assert review.count(proof_call) == 1

    playbook = (FACTORY / 'playbooks/review.md').read_text()
    order = ('triage.md', '(../references/automated-review.md)', 'Decide blast radius after code review', 'route `blast-radius`', 'Prove gap sweep', '**Proof report**', 'route `hitl`', '**Changes brief**')
    positions = [playbook.index(marker) for marker in order]
    assert positions == sorted(positions)
    assert 'axes' not in playbook
    assert 'approve the exact text' in playbook

    shipping = (FACTORY / 'references/shipping.md').read_text()
    assert shipping.index('[Automated review](automated-review.md)') < shipping.index('[Review](../playbooks/review.md)')
    assert 'explicitly requested' in shipping


def test_review_code_selects_objectives_and_spawns_per_objective_partition():
    code = (REPO / 'plugins/wf/skills/review/playbooks/code.md').read_text()
    inputs = code.split('## Inputs\n')[1].split('\n## ')[0]
    assert '--axes' not in code and 'axis' not in code.lower()
    assert 'orchestrator selects objectives' in inputs
    assert '4. Select objectives.' in code
    assert 'one fresh read-only `general-purpose` subagent per selected objective and partition' in code
    assert 'role `code reviewer`' in code
    assert not re.search(r'(?:claude|gpt)-[a-z0-9.-]+', code)
    assert '| Always |' not in code
    assert 'recorded reason for every omission' in code.split('## Completion criteria\n')[1]
    objectives = (REPO / 'plugins/wf/skills/review/references/objectives.md').read_text()
    for name in ('correctness', 'design', 'reliability', 'security', 'testing', 'requirements'):
        assert f'`{name}`' in objectives
    references = REPO / 'plugins/wf/skills/review/references'
    for retired in ('bug', 'quality', 'smells', 'initiative'):
        assert not (references / f'{retired}-review-guidance.md').exists()
    automated = (FACTORY / 'references/automated-review.md').read_text()
    assert '--axes' not in automated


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
    assert 'Skip PR operations' in outcome
    assert '`already-satisfied`' in FINALIZE
    feature = (FACTORY / 'playbooks/feature.md').read_text()
    assert feature.index('For `already-satisfied`') < feature.index('**Integration tests.**')
    assert 'null PR/pushed head' in feature
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'open no-change task' in post and 'read-back completed closure' in post


def test_chore_scope_and_publication_contract():
    chore = (ROOT / 'references/chore.md').read_text()
    for value in ('multiple subagents', 'disjoint write scopes', 'Theory, InlineData, MemberData',
                  'Preserve behavioral coverage', 'edit-only mode', 'Never publish partial cleanup'):
        assert value in chore
    assert 'role `swarm chore`' in chore
    assert 'never amend task commits' in PUBLICATION
    assert 'never repeat a verified cleanup' in PUBLICATION
    assert 'same PR number' in PUBLICATION
