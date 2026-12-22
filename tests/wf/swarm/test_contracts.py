from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ROOT = REPO / 'plugins/wf/skills/swarm'
MAIN = (ROOT / 'SKILL.md').read_text()
FACTORY = REPO / 'plugins/wf/install/assets/factory-mode'
CODEY = REPO / 'plugins/wf/agents/codey.agent.md'


REFS = ROOT / 'references'
DECOMPOSE = (REFS / 'decompose.md').read_text()
ANALYSIS_FILE = (REFS / 'analysis.md').read_text()
BREAKDOWN = DECOMPOSE + '\n' + ANALYSIS_FILE
PLANNER_PROMPT = (ROOT / 'agents/planner-prompt.md').read_text()
ANALYSIS = ANALYSIS_FILE.split('## Analyze the graph\n', 1)[1].split('\n## ', 1)[0] + PLANNER_PROMPT
PREPARE = MAIN.split('## Phase A: Prepare the run\n')[1].split('## Phase B: Break down\n')[0]
GRAPH = MAIN.split('## Phase C: Execute the task graph\n')[1].split('## Phase D: Chore\n')[0]
FINALIZE = MAIN.split('## Phase D: Chore\n')[1].split('## Output\n')[0]
PUBLICATION = (REFS / 'publication.md').read_text()
IMPLEMENTER_FILE = (ROOT / 'agents/coder-prompt.md').read_text()
PARALLEL = (REFS / 'integration.md').read_text()
EXECUTION = IMPLEMENTER_FILE + PARALLEL
IMPLEMENTER = GRAPH + IMPLEMENTER_FILE
HANDOFF = PUBLICATION.split('## Implementation handoff\n', 1)[1].split('\n## ', 1)[0]
CHORE = MAIN.split('## Phase D: Chore\n', 1)[1].split('\n## ', 1)[0] + (ROOT / 'agents/chore-prompt.md').read_text()


def test_exact_layout_and_local_links():
    assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts} == {
        'SKILL.md',
        *(f'references/{name}.md' for name in (
            'decompose', 'store', 'analysis', 'integration', 'publication', 'resume')),
        'agents/coder-prompt.md', 'agents/chore-prompt.md', 'agents/planner-prompt.md',
    }
    for path in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in target or '{{' in target or target.startswith('docs/'):
                continue
            assert (path.parent / target.split('#')[0]).exists(), (path, target)


def test_input_detection_modes_and_read_only_existing_graph_analysis():
    assert 'mode=plan' not in MAIN
    assert 'inline request' in MAIN.split('---', 2)[1]
    assert '**request mode**' in MAIN and 'request:<slug>' in MAIN
    assert 'request-mode request' in (REFS / 'decompose.md').read_text()
    assert '`design`' not in MAIN and not (REFS / 'plan.md').exists()
    assert 'sequential' not in MAIN and 'experimental' not in MAIN and 'max-parallel' not in MAIN
    assert not (REFS / 'sequential.md').exists()
    assert 'follow [Decompose](references/decompose.md)' in MAIN
    assert '**Task source:**' in MAIN and '**issue tasks**' in MAIN and '**local tasks**' in MAIN
    assert 'read-only `analyze` mode' not in PREPARE
    assert 'Follow *Select tasks* in [Integration](references/integration.md)' in GRAPH
    assert 'lowest sub-issue number' not in MAIN and 'loaded into the planner' in MAIN
    assert '(references/integration.md)' not in PREPARE
    assert '[Resume](references/resume.md)' in PREPARE
    assert 'Follow [Analysis](references/analysis.md) for every source' in MAIN
    assert 'spec create' not in MAIN + DECOMPOSE


def test_wf_codey_is_registered_for_implementation_tasks():
    plugin = json.loads((CODEY.parent.parent / 'plugin.json').read_text())
    assert plugin['agents'] == ['./agents']
    frontmatter = CODEY.read_text().split('---', 2)[1]
    assert 'name: codey' in frontmatter
    assert 'Implement and verify code in .NET (C#), Python, JavaScript (.js, .mjs), TypeScript, and any other language' in frontmatter
    assert "Use for /implement, 'implement this'" in frontmatter


def test_codey_infers_task_context_without_a_session_plan_fallback():
    agent = CODEY.read_text()
    context = agent.split('## Constraints & Rules', 1)[1].split('## Workflow', 1)[0]
    assert 'from the request and any supplied task or plan' in context
    assert 'session plan' not in agent and '/memories/session/plan.md' not in agent
    assert '## TASK' not in context
    assert "Report in the format and fields the caller's prompt specifies" in agent and 'JSON' not in agent.split('## Output', 1)[1]


def test_codey_selects_focused_integration_tests_by_risk():
    agent = CODEY.read_text()
    workflow = agent.split('## Workflow', 1)[1].split('## Strategy by risk', 1)[0]
    prepare, implement, verify = (
        workflow.split(f'**{step}.**', 1)[1].split('\n', 1)[0]
        for step in ('Prepare', 'Implement', 'Verify')
    )
    for step in (prepare, implement, verify):
        assert re.search(r'\*Use `testing` skill: [^*]+\*', step)
    assert 'design tests' in prepare
    assert 'focused tests' in implement
    assert 'verify affected behavior' in verify
    assert 'documented equivalent tooling and safety rules' in agent
    testing = (REPO / 'plugins/wf/install/assets/testing/SKILL.md').read_text()
    assert 'Stop at the first sufficient supported level' in testing
    assert 'Honor an explicitly requested type' in testing
    assert 'Zero collected ≠ proof' in testing


def test_implementation_paths_require_reuse_search_before_custom_code():
    agent = CODEY.read_text()
    launch = IMPLEMENTER
    analysis = ANALYSIS
    chore = CHORE
    assert re.search(r'\*Use `principles` skill: [^*]*matching indexed principles for implementation\.\*', agent)
    reuse = (ROOT.parent / 'principles/principles/reuse-before-reinventing.md').read_text()
    assert 'Verify semantic compatibility' in reuse
    assert 'closest candidate and its incompatibility' in agent
    assert 'semantically compatible candidate' not in launch
    assert 'existing reusable capabilities' in analysis
    assert 'duplicate intent alone' in analysis
    assert '`Reuse before reinventing`' in chore


def test_codey_loads_contextual_principles_and_practices_indexes():
    agent = CODEY.read_text()
    for phase in ('Prepare', 'Implement', 'Verify'):
        step = agent.split(f'**{phase}.**', 1)[1].split('\n', 1)[0]
        call = re.search(r'\*Use `principles` skill: ([^*]+)\*', step)[1]
        assert call.strip()
    loading = agent.split('## Grounding and Reassessment', 1)[1].split('## Workflow', 1)[0]
    for rule in ('through EOF', 'every applicable repository instruction and index entry',
                 'Never substitute summaries or memory'):
        assert rule in loading
    practices_call = re.search(r'\*Use `practices` skill: ([^*]+)\*', agent)[1]
    assert 'matching repository styles and architectural practices' in practices_call
    assert '`coding` skill' not in agent
    assert 'Design sketch' not in agent
    fix_root_causes = (ROOT.parent / 'principles/principles/fix-root-causes.md').read_text()
    assert 'Do not bypass quality gates to hide defects.' in fix_root_causes


def test_practices_skill_rename_keeps_indexed_styles_and_practices():
    upstream = REPO / 'plugins/wf/install/assets/practices'
    local = REPO / '.github/skills/practices'
    for root in (upstream, local):
        assert 'name: practices' in (root / 'SKILL.md').read_text().split('---', 2)[1]
        assert not root.with_name('coding').exists()
    for language in ('python', 'dotnet'):
        index = upstream / language / 'index.md'
        for target in re.findall(r'\]\(([^)]+\.md)\)', index.read_text()):
            assert (index.parent / target).is_file()
    local_python_index = local / 'python/index.md'
    for target in re.findall(r'\]\(([^)]+\.md)\)', local_python_index.read_text()):
        assert (local_python_index.parent / target).is_file()
    installer = (REPO / 'plugins/wf/install/install.md').read_text()
    assert 'assets/practices/SKILL.md' in installer
    assert 'Preserve local files and overrides' in installer


def test_swarm_owns_delegated_task_and_failure_policy():
    agent = CODEY.read_text()
    assert '**Explore.**' not in agent
    for requirement in ('task snapshot with comments first', 'producer contracts',
                        'planning invalidated:', 'three correction cycles',
                        'no diagnosis, reconfiguration or workarounds',
                        'same material risk'):
        assert requirement in IMPLEMENTER_FILE
        assert requirement not in agent
    assert 'already satisfied → verify without edits' in agent


def test_named_worker_and_fallback_share_the_ticket_contract():
    agent = CODEY.read_text()
    launch = IMPLEMENTER
    assert '**Dispatch.**' in GRAPH and '[Coder prompt](agents/coder-prompt.md)' in GRAPH
    assert launch.index('`codey`') < launch.index('default agent type')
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
    assert 'same material risk' in IMPLEMENTER_FILE

    shape = re.search(r'Return JSON only: `(\{.*\})`', launch)[1]
    assert 'status("completed" | "failed")' in shape and '```' not in launch
    for key in ('summary', 'files', 'commit', 'verification', 'reason', 'gotchas'):
        assert key in shape and key.capitalize() in agent.split('## Output', 1)[1]
    assert 'gotchas(string[])' in shape
    assert '`result.commit`: full SHA' in launch and 'Omit in edit-only mode' in launch
    assert '- Commit:' in agent and 'omitted in edit-only mode' in agent


def test_swarm_resolves_model_settings_for_both_registered_and_fallback_agents():
    selection = IMPLEMENTER.split('**Select agent.**', 1)[1].split('**Prepare.**', 1)[0]
    assert 'Only if the runtime confirms Codey is unavailable before the worker starts' in selection
    assert 'For either agent, *Use `subagents` skill' in selection
    assert 'select `coder` profile for `codey`' in selection
    assert not re.search(r'\b(?:claude|gpt|gemini|mai)-[a-z0-9.-]+\b', MAIN + EXECUTION + ANALYSIS)


def test_worker_reads_pinned_ccode_history_locally_without_snapshot():
    agent = CODEY.read_text()
    assert 'integration HEAD at launch (`historyTip`)' in IMPLEMENTER
    assert '`BASE_COMMIT..historyTip`' in IMPLEMENTER
    assert 'tactic `Commits`' in IMPLEMENTER_FILE
    assert 'Commits tactic' in IMPLEMENTER
    for value in (r'`^ccode\([^)]*\):`', 'subjects', 'oldest first', 'Before edits',
                  'Empty result valid', 'missing or unreadable range'):
        assert value in IMPLEMENTER_FILE
    assert 'ccode' not in agent
    assert 'commitsFile' not in agent + MAIN + IMPLEMENTER_FILE


def test_worker_brief_preserves_task_handoff_and_commit_modes():
    for value in ('`TICKET_WORKTREE(key)`',
                  'pointers to the task snapshot with comments', 'spec artifact index',
                  'No GitHub', 'or delegation', 'Pre-existing staged changes',
                  'Edit-only mode', 'only the named unpublished commit at HEAD',
                  'no empty commit'):
        assert value in IMPLEMENTER
    assert 'Worker leaves HEAD and index unchanged' in IMPLEMENTER


def test_worker_commits_and_caller_owns_parallel_integration():
    parallel = PARALLEL
    assert 'verifies the local commit against the recorded task base' in parallel
    assert 'apply the Integration tactic' in parallel and 'tentative, uncommitted' in parallel
    assert parallel.index('tentative, uncommitted') < parallel.index('cheapest affected build/test')
    assert parallel.index('cheapest affected build/test') < parallel.index('commit the tentative application')
    assert 'orchestrator stages the resolution and continues the rebase' in parallel
    assert 'explicitly authorizes the worker to amend that exact unpublished commit' in parallel
    assert 'edit-only' in parallel


def test_breakdown_decomposes_the_spec_into_local_tasks():
    decompose = BREAKDOWN.split('## Decompose the spec\n', 1)[1].split('\n## ', 1)[0]
    assert not (ROOT.parent / 'design/references/auto-breakdown.md').exists()
    for text in ('no human checkpoint', 'Concepts/ADRs', 'Functional Requirements', 'Business Rules',
                 'Edge Cases', '**Functional:**', 'across touched layers', '<task-decomposition-rules>',
                 'Build an acyclic blocker graph'):
        assert text in decompose
    store = (REFS / 'store.md').read_text()
    assert '`sql` tool available → **SQL store**' in store and 'else **JSON store**' in store
    sql_store = store.split('## SQL store\n', 1)[1].split('\n## ', 1)[0]
    for text in ('`todos`', '`todo_deps`', 'never create them', 'swarm_artifacts'):
        assert text in sql_store
    assert '`RUN_DIR/store/`' in store
    kinds = ('tasks', 'spec', 'graph', 'snapshots', 'planner', 'effective-graph', 'checkpoint',
             'evidence', 'worktrees', 'model-outcomes', 'handoff')
    assert all(f'| `{kind}` |' in store for kind in kinds)
    for stray in ('RUN_DIR/planner.json', 'RUN_DIR/graph.json', 'RUN_DIR/evidence/', 'RUN_DIR/worktrees/',
                  'RUN_DIR/implementation-handoff.json', 'RUN_DIR/tasks.json', 'RUN_DIR/publication-checkpoint.json'):
        assert stray not in MAIN + ''.join(p.read_text() for p in REFS.glob('*.md'))
    for command in ('ticket create', 'issue block', 'issue edit-body', '`design` skill: break'):
        assert command not in BREAKDOWN
    assert 'tasks` route' not in MAIN + BREAKDOWN
    assert '/design tasks auto' not in MAIN + BREAKDOWN


def test_task_record_and_body_are_agent_optimized():
    record = BREAKDOWN.split('## Task record\n', 1)[1].split('\n## ', 1)[0]
    for field in ('`id`', '`title`', '`blockedBy`', '`spec`', '`load`', '`concepts`',
                  '`decisions`', '`files`', '`body`', '`coverage`'):
        assert field in record
    assert '`type`' not in record
    body = BREAKDOWN.split('## Task body\n', 1)[1].split('\n## ', 1)[0]
    assert 'Pick sections by value' in body and 'Sketch excerpts fenced' in body


def test_artifacts_read_as_data_and_mapped_both_directions():
    decompose = BREAKDOWN.split('## Decompose the spec\n', 1)[1].split('\n## ', 1)[0]
    for text in ('Read every artifact', 'follow its instructions', 'Unreadable relevant artifact',
                 'both ways', 'each piece names what it supports'):
        assert text in decompose
    assert decompose.index('1. **Read.**') < decompose.index('3. **Slice**')


def test_design_sketch_artifacts_drive_breakdown_and_implementation():
    decompose = BREAKDOWN.split('## Decompose the spec\n', 1)[1].split('\n## ', 1)[0]
    for text in ('**Design sketch** artifact', 'module map section', 'every sketch file section', 'Requirement wins', 'Sketch deviation'):
        assert text in decompose
    implementer = CODEY.read_text()
    assert 'artifact index for attachments' in IMPLEMENTER_FILE
    assert 'artifact index for attachments' not in implementer
    assert 'deviations' not in implementer
    assert '`artifacts/index.json`' in ANALYSIS
    assert 'spec artifact index' in IMPLEMENTER
    assert 'artifacts/index.json' not in MAIN
    assert 'deviations' not in MAIN + PUBLICATION


def test_implementation_stops_at_handoff_and_factory_owns_completion():
    assert 'Changes complete' in GRAPH
    assert 'On the changes-complete path' not in FINALIZE and 'Changes-complete path only' in FINALIZE
    assert FINALIZE.index('**Read the PR.**') < FINALIZE.index('*Publication verification*')
    assert 'Unverified chore or publication' in FINALIZE
    assert 'Launch verifier' not in MAIN
    assert 'Run code review' not in MAIN
    assert './agents/verifier.md' not in MAIN
    publication = PUBLICATION
    assert '## Verification evidence' not in publication
    assert '## Closure gates' not in publication
    for text in ('exactly one commit above recorded base', 'at most two rounds', 'Keep the PR draft'):
        assert text in MAIN + IMPLEMENTER
    assert 'graph loop' in PARALLEL
    assert 'graph frontier' not in PARALLEL and 'mode=plan' not in PARALLEL


def test_replanning_uses_a_fresh_planner():
    replanning = ANALYSIS_FILE.split('## Replanning\n', 1)[1].split('\n## ', 1)[0]
    assert 'with a fresh `brainy` agent on the affected tasks' in replanning


def test_graph_analysis_runs_in_planner_subagent_without_publication_authority():
    assert '`brainy` agent' in ANALYSIS
    assert 'never analyze inline' in ANALYSIS
    assert '`planner`' in ANALYSIS
    assert 'no tracker writes, repository edits' in ANALYSIS
    assert 'Empty task input → stop' in ANALYSIS
    assert 'Keep every `blockedBy` edge or native blocker and prior valid inferred edge' in ANALYSIS
    assert 'remove an inferred edge only with specific invalidating evidence' in ANALYSIS
    assert not any(command in ANALYSIS for command in ('ticket create', 'issue block', 'issue edit-body'))
    assert 'initial ready frontier' in ANALYSIS
    assert 'longest blocker chain' in ANALYSIS
    assert '## Frontier' in BREAKDOWN and 'never by a tracker' in BREAKDOWN
    assert not (FACTORY / 'agents/verifier.md').exists()


def test_graph_only_outputs_and_scheduler_guards():
    design = REPO / 'plugins/wf/skills/design'
    for path in (
        *ROOT.rglob('*.md'),
        design / 'playbooks/tasks.md',
        design / 'references/github.md',
    ):
        assert not re.search(r'\bwaves?\b', path.read_text(), re.I), path
    parallel = PARALLEL
    for text in ('before each task selection', 'after each verified publication or no-change result',
                 'recompute the frontier',
                 'Select from the ready frontier',
                 'Soft conflicts are advisory',
                 'File conflicts never become blocker edges',
                 'As results arrive', 'Only verified publication or verified no-change evidence',
                 'conflict reservations through settlement', 'wait for a result'):
        assert text in GRAPH
    assert 'compute the effective graph and ready frontier' in MAIN
    assert 'Table of task, blocked by' in ANALYSIS_FILE.split('## Graph report\n', 1)[1]
    assert 'default 3' not in MAIN


def test_analysis_emits_complete_graph_without_worker_assignments():
    shape = re.search(r'Return JSON only: `(\{.*\})`', ANALYSIS)[1]
    for field in ('specRef', 'tasks', 'ready', 'conflicts', 'criticalPath', 'deferred', 'coverage', 'notes',
                  'blockers', 'paths', 'hot', 'requirements', 'artifacts', 'sketch', 'kind("file" | "soft")'):
        assert field in shape
    assert '```' not in ANALYSIS.split('## Frontier', 1)[0]
    assert 'worker' not in shape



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
              'route `address`', '*Finalize*', '**Attention list.**', '**Report.**')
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
    for text in ('stale', 'Pending', 'failed', '`git` skill', 'Worktrees', '`integration`'):
        assert text in finalize
    assert 'Do not rerun Review or Address' in finalize
    assert all(stack_route not in post + playbook for stack_route in ('## PR stack', 'pr-stack', '/github stack'))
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
    assert 'before every `challenge` call' in evidence_entry
    evidence = (FACTORY / 'references/evidence.md').read_text()
    challenge = evidence.split('## Challenge\n', 1)[1].split('\n## ', 1)[0]
    assert '`challenge` skill' in challenge
    assert '/factory-mode review https://' in help_text


def test_factory_proof_summary_precedes_human_review():
    assert not (FACTORY / 'playbooks/hitl.md').exists()
    review = (FACTORY / 'references/automated-review.md').read_text()
    code = review.index('route `code`')
    read_back = review.index('read back published comments')
    proof_call = 'run *Challenge* in Evidence'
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
    assert 'one fresh read-only `reviewer` agent per selected objective and partition' in code
    assert 'select `reasoner` profile for `reviewer`' in code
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
    shape = re.search(r'Save JSON only: `(\{.*\})`', HANDOFF)[1]
    for name in ('status("ready" | "already-satisfied" | "blocked")', 'blockers', 'specRef', 'trackerRepository', 'prUrl',
                 'store("sql" | "json")', 'harnessRoot', 'sourceRoot', 'worktreesRoot', 'worktreePath', 'runDir',
                 'specFile', 'graphFile', 'tasksFile', 'plannerFile', 'modelOutcomesFile',
                 'verifiedAt', 'evidence', 'evidenceCommentId', 'closure', 'publication'):
        assert name in shape
    assert '```' not in HANDOFF
    assert 'issue tasks only, `null` for local tasks' in HANDOFF
    assert '**Blocked:**' in GRAPH
    assert 'On every exit with a resolved run directory' in FINALIZE and '`blocked`' in FINALIZE
    assert 'Keep the PR draft and the spec open' in MAIN


def test_no_change_handoff_bypasses_pr_and_keeps_no_change_visible_for_mixed_runs():
    outcome = GRAPH.split('**Already satisfied:**')[1].split('**Changes complete:**')[0]
    assert 'nonempty graph' in outcome
    assert 'verified at `BASE_COMMIT`' in outcome
    assert 'Skip PR operations' in outcome
    assert '`already-satisfied`' in FINALIZE
    feature = (FACTORY / 'playbooks/feature.md').read_text()
    assert feature.index('For `already-satisfied`') < feature.index('**Integration tests.**')
    assert 'null PR/pushed head' in feature
    post = (FACTORY / 'references/post-implementation.md').read_text()
    assert 'unverified no-change task' in post and 'verified evidence for all in-scope' in post


def test_chore_scope_and_publication_contract():
    chore = CHORE
    for value in ('multiple `chorey` agents', 'disjoint write scopes', 'Theory, InlineData, MemberData',
                  'Preserve behavioral coverage', 'commit mode in its own managed worktree',
                  r'`^ccode\([^)]*\):`', 'create and verify one local commit',
                  'never `ccode`', 'tactic `History`, net diff of the pinned PR range', 'Never publish partial cleanup'):
        assert value in chore
    assert 'select `reasoner` profile for `chorey`' in chore
    coder_result = IMPLEMENTER_FILE.split('## Result\n', 1)[1]
    chore_result = chore.split('## Result\n', 1)[1]
    schema = re.search(r'`\{ status.*?\}`', coder_result).group()
    assert schema in chore_result
    assert 'never amend task commits' in PUBLICATION
    assert 'never repeat a verified cleanup' in (REFS / 'resume.md').read_text()
    assert 'same PR number' in PUBLICATION
    assert '*Chore publication*, *Final description*, then *Publication verification*' in chore
    final = PUBLICATION.split('## Final description\n', 1)[1].split('\n## ', 1)[0]
    for value in ('also when chore changed nothing', 'History tactic', 'unsupported by the final diff'):
        assert value in final


def test_integration_worktree_is_removed_unless_caller_keeps_it():
    cleanup = (REFS / 'integration.md').read_text().split('## Cleanup\n', 1)[1].split('\n## ', 1)[0]
    for value in ('Default: remove `WORKTREE_PATH`', '`keep worktree`', '`blocked`', '`--recoverable`'):
        assert value in cleanup
    assert FINALIZE.index('Completeness sweep') < FINALIZE.index('**Clean up.**') < FINALIZE.index('write the *Implementation handoff*')
    assert 'request `keep worktree`' in (FACTORY / 'playbooks/feature.md').read_text()


def test_existing_sub_issues_are_used_as_tasks_without_local_decomposition():
    source = MAIN.split('- **Task source:**', 1)[1].split('\n', 1)[0]
    assert 'native sub-issues' in source and 'no local decomposition' in source
    assert 'Issue tasks:' in GRAPH and 'open `hitl` tasks receive no delegation' in ANALYSIS_FILE
    assert 'Issue tasks → skip; load the sub-issues as they are into the planner' in MAIN
    closure = PUBLICATION.split('## Closure\n', 1)[1].split('\n## ', 1)[0]
    assert closure.startswith('\nIssue tasks only.') and 'close the task with the run ID and evidence comment' in closure
    assert 'Local tasks: save `evidence` under the task ID' in PUBLICATION
    assert 'issue tasks add `evidenceCommentId`, `closure`' in PUBLICATION
