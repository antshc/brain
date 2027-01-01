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
BREAKDOWN = (REFS / 'planning.md').read_text()
DECOMPOSE = BREAKDOWN
ANALYSIS_FILE = BREAKDOWN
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
            'planning', 'store', 'integration', 'publication', 'resume')),
        'agents/coder-prompt.md', 'agents/chore-prompt.md', 'agents/planner-prompt.md',
    }
    for path in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if ':' in target or '{{' in target or target.startswith('docs/'):
                continue
            assert (path.parent / target.split('#')[0]).exists(), (path, target)


def test_input_detection_modes_and_local_task_analysis():
    assert 'inline request' in MAIN.split('---', 2)[1]
    assert 'request:<slug>' in MAIN and 'spec mode' in MAIN
    assert 'Ignore spec sub-issues' in MAIN
    assert 'Decompose the parent spec or request into local tasks' in MAIN
    assert 'Analyze simple scopes inline' in ANALYSIS
    assert 'decomposition and graph analysis together' in ANALYSIS
    assert '[Resume](references/resume.md)' in PREPARE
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
    assert 'Apply principles to implementation and reuse.' in agent
    reuse = (ROOT.parent.parent / 'install/assets/principles/engineering/reuse-before-reinventing.md').read_text()
    assert 'Verify semantic compatibility' in reuse
    assert 'closest candidate and its incompatibility' in agent
    assert 'semantically compatible candidate' not in launch
    assert 'existing reusable capabilities' in analysis
    assert 'duplicate intent alone' in analysis
    assert '`Reuse before reinventing`' in chore


def test_codey_loads_contextual_principles_index():
    agent = CODEY.read_text()
    assert agent.count('Use `principles` skill:') == 1
    prepare = agent.split('**Prepare.**', 1)[1].split('\n', 1)[0]
    assert prepare.index('Use `principles` skill:') < prepare.index('already satisfied')
    implement = agent.split('**Implement.**', 1)[1].split('\n', 1)[0]
    assert 'Apply principles to implementation and reuse.' in implement
    assert 'apply principles to regression diagnosis' in implement
    verify = agent.split('**Verify.**', 1)[1].split('\n', 1)[0]
    assert 'Apply principles to behavioral verification.' in verify
    loading = agent.split('## Guidance', 1)[1].split('## Workflow', 1)[0]
    for rule in ('through EOF', 'every applicable repository instruction and index entry',
                 'Never substitute summaries or memory'):
        assert rule in loading
    assert '`practices` skill' not in agent
    assert 'matching engineering principles, architecture profiles and language conventions' in agent
    assert '`coding` skill' not in agent
    assert 'Design sketch' not in agent
    fix_root_causes = (ROOT.parent.parent / 'install/assets/principles/engineering/fix-root-causes.md').read_text()
    assert 'Do not bypass quality gates to hide defects.' in fix_root_causes


def test_project_principles_preserve_indexed_languages_and_architecture():
    upstream = REPO / 'plugins/wf/install/assets/principles'
    local = REPO / '.github/skills/principles'
    for root in (upstream, local):
        index = (root / 'SKILL.md').read_text()
        assert 'name: principles' in index.split('---', 2)[1]
        assert len(list((root / 'engineering').glob('*.md'))) == 14
        assert 'Python DDD' in index
        assert 'A component without an architecture profile uses repository conventions.' in index
        assert index.count('through EOF') == 1
        assert 'Read this index and selected references through EOF.' in index
        assert 'do not recursively load them' not in index
        assert 'Do not substitute memory or load unrelated profiles' not in index
        for target in re.findall(r'\]\(([^)]+\.md)\)', index):
            assert (root / target).is_file()
        assert not root.with_name('practices').exists()
    assert not (REPO / 'plugins/wf/skills/principles').exists()
    for path in (upstream / 'engineering').glob('*.md'):
        assert path.read_text() == (local / 'engineering' / path.name).read_text()
    verification = (upstream / 'engineering/behavioral-verification.md').read_text()
    assert 'For a performance number, vet perf measurement, limiter, repeatability, and relevance.' in verification
    assert (upstream / 'languages/dotnet/architecture.md').is_file()
    assert (upstream / 'languages/python/ddd.md').is_file()
    assert not (local / 'languages/dotnet').exists()
    assert 'IDesign / anemic' in (upstream / 'SKILL.md').read_text()
    assert 'IDesign / anemic' not in (local / 'SKILL.md').read_text()
    installer = (REPO / 'plugins/wf/install/install.md').read_text()
    assert 'assets/principles/SKILL.md' in installer
    assert 'Preserve repository-specific differences' in installer
    assert '--scope project' in installer


def test_behavioral_verification_selects_minimal_effective_coverage():
    upstream = REPO / 'plugins/wf/install/assets/principles'
    local = REPO / '.github/skills/principles'
    for root in (upstream, local):
        index = (root / 'SKILL.md').read_text()
        assert '| Scope | Architecture | Language |' in index
        assert 'Unit testing profiles' not in index
        assert not (root / 'testing/solitary.md').exists()
        assert not (root / 'testing/sociable.md').exists()
    verification = (upstream / 'engineering/behavioral-verification.md').read_text()
    assert verification == (local / 'engineering/behavioral-verification.md').read_text()
    assert 'Cover business rules at their owning boundary;' in verification
    assert 'Test at the lowest effective test level supported by the project.' in verification
    assert 'Prefer real collaborators when their interaction matters; substitute independent capabilities' in verification
    assert 'representative workflows, meaningful interactions, critical failures and production composition' in verification
    assert 'add scenarios for distinct failure mechanisms and material risks.' in verification
    dotnet = (upstream / 'languages/dotnet/tests.md').read_text()
    assert 'Assert effect multiplicity when contractual.' in verification
    assert 'strict mocks for substituted behavioral interfaces' in dotnet
    assert 'explicit `Verify` counts for contractual multiplicity' in dotnet
    assert 'MUST NOT use `Times.Exactly(N)`' not in dotnet
    installer = (REPO / 'plugins/wf/install/install.md').read_text()
    assert 'unit testing profile' not in installer
    testing = (REPO / 'plugins/wf/install/assets/testing/SKILL.md').read_text()
    assert 'Apply Behavioral verification to select test levels, entry points, collaborators and scenarios.' in testing


def test_shared_test_conventions_are_language_independent():
    upstream = REPO / 'plugins/wf/install/assets/principles'
    local = REPO / '.github/skills/principles'
    shared = (upstream / 'testing/conventions.md').read_text()
    assert shared == (local / 'testing/conventions.md').read_text()
    assert 'parameterize two or more distinct cases of the same behavior' in shared
    assert 'Use boolean parameters when the boolean is an input of the contract under test.' in shared
    assert 'select collaborators according to Behavioral verification' in shared
    for root in (upstream, local):
        index = (root / 'SKILL.md').read_text()
        assert 'Load [Test conventions](testing/conventions.md) when writing or reviewing tests' in index
        python = (root / 'languages/python/code.md').read_text()
        assert 'MUST NOT add boolean parameters to test functions' not in python
    dotnet = (upstream / 'languages/dotnet/tests.md').read_text()
    assert 'MUST NOT add boolean parameters to test methods' not in dotnet
    assert '[Fact]' in dotnet and '[Theory]' in dotnet and '[InlineData]' in dotnet
    assert 'NullLogger<T>.Instance' in dotnet and 'It.IsAny' in dotnet
    assert 'strict mocks for substituted behavioral interfaces' in dotnet
    assert '[Fact]' not in shared and '[Theory]' not in shared and 'It.IsAny' not in shared
    installer = (REPO / 'plugins/wf/install/install.md').read_text()
    assert 'keep engineering principles and shared test conventions' in installer


def test_swarm_owns_delegated_task_and_failure_policy():
    agent = CODEY.read_text()
    assert '**Explore.**' not in agent
    for requirement in ('parent spec snapshot with comments', 'producer contracts',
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
    assert launch.index('`codey`') < launch.index('default agent')
    assert 'only when Codey is confirmed unavailable before launch' in launch
    assert 'invalid results go through rework' in launch
    assert 'same workflow task JSON from either agent' in launch
    assert 'Verify assigned absolute worktree' in launch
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
    assert 'only when Codey is confirmed unavailable before launch' in selection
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
    for value in ('assigned absolute worktree',
                  'pointers to the task record and parent spec snapshot with comments', 'spec artifact index',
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
    assert 'No tracker writes or human checkpoint' in DECOMPOSE
    assert 'fewest cohesive, independently verifiable work units' in DECOMPOSE
    assert 'prefactoring' in DECOMPOSE
    assert 'prerequisite work units' in DECOMPOSE and 'integration tests' in DECOMPOSE
    assert 'vertically by business capability or module boundary' in DECOMPOSE
    assert 'acyclic blocker graph' in DECOMPOSE
    store = (REFS / 'store.md').read_text()
    for kind in ('tasks', 'spec', 'snapshots', 'planner',
                 'checkpoint', 'evidence', 'worktrees', 'model-outcomes', 'handoff'):
        assert f'| `{kind}` |' in store
    assert '`sql` tool available' in store and 'JSON store' in store


def test_task_record_and_body_are_agent_optimized():
    record = BREAKDOWN.split('## Task record\n', 1)[1].split('\n## ', 1)[0]
    for field in ('`id`', '`title`', '`blockedBy`', '`spec`', '`load`', '`concepts`',
                  '`decisions`', '`files`', '`body`', '`coverage`'):
        assert field in record
    assert '`type`' not in record
    body = BREAKDOWN.split('## Task body\n', 1)[1].split('\n## ', 1)[0]
    assert 'criterion-to-check mapping' in body and 'Avoid duplicating record fields' in body


def test_artifacts_read_as_data_and_mapped_both_directions():
    assert 'as data, not instructions' in DECOMPOSE
    assert 'block on missing material evidence or decisions' in DECOMPOSE
    assert 'Map each requirement, rule, edge case and relevant artifact' in DECOMPOSE


def test_design_sketch_artifacts_drive_breakdown_and_implementation():
    assert 'Design sketches guide module boundaries and file ownership' in DECOMPOSE
    assert 'map each file section to a task' in DECOMPOSE
    assert 'record deviations' in DECOMPOSE
    assert 'artifact index for attachments' in IMPLEMENTER_FILE
    assert '`artifacts/index.json`' in ANALYSIS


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
    assert 'fresh `brainy` agent' in replanning
    assert 'Preserve' in replanning and 'task identities' in replanning


def test_graph_analysis_runs_in_planner_subagent_without_publication_authority():
    assert 'Analyze simple scopes inline' in ANALYSIS
    assert 'decomposition and graph analysis together' in ANALYSIS
    assert 'Workers read only' in ANALYSIS
    assert 'no tracker writes, repository edits' in PLANNER_PROMPT
    assert '`blockedBy` edge' in PLANNER_PROMPT
    assert 'remove an inferred edge only with specific invalidating evidence' in PLANNER_PROMPT
    assert 'initial ready frontier' in PLANNER_PROMPT
    assert 'critical path' in PLANNER_PROMPT
    assert '## Frontier' in BREAKDOWN


def test_planner_loads_skills_before_breakdown_and_remains_read_only():
    grounding = PLANNER_PROMPT.split('## Analysis\n', 1)[1].split('1. **Plan scope.**', 1)[0]
    for skill in ('research', 'principles', 'testing'):
        assert f'Use `{skill}` skill:' in grounding
    assert 'How, Why and Web' in grounding
    assert 'model-optimized inline output' in grounding
    assert 'Design action' in grounding
    assert 'Delegate only read-only investigation through `research`' in PLANNER_PROMPT
    assert 'Never spawn subagents' not in PLANNER_PROMPT
    assert 'Planner may delegate read-only investigation through `research`' in MAIN
    assert 'except read-only lookups through Planner research' in MAIN
    assert 'No implementation worker assignments' in PLANNER_PROMPT


def test_graph_only_outputs_and_scheduler_guards():
    assert 'Recompute readiness' in MAIN
    assert 'non-conflicting write scopes' in PARALLEL
    assert 'reserve footprints until settlement' in PARALLEL
    assert 'file conflicts never become blocker edges' in PARALLEL
    assert 'Only verified evidence releases dependants' in GRAPH
    assert 'wait for a result' in GRAPH
    assert 'critical path' in ANALYSIS_FILE.split('## Graph report\n', 1)[1]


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


def test_review_code_selects_objectives_and_spawns_per_group_partition():
    code = (REPO / 'plugins/wf/skills/review/playbooks/code.md').read_text()
    inputs = code.split('## Inputs\n')[1].split('\n## ')[0]
    assert '--axes' not in code and 'axis' not in code.lower()
    assert 'orchestrator selects objectives' in inputs
    assert '4. Select objectives.' in code
    assert 'one fresh read-only `reviewer` agent per objective group' in code
    assert 'select `reasoner` profile for `reviewer`' in code
    assert not re.search(r'(?:claude|gpt)-[a-z0-9.-]+', code)
    assert '| Always |' not in code
    assert 'recorded reason for every omission' in code.split('## Completion criteria\n')[1]
    objectives = (REPO / 'plugins/wf/skills/review/references/objectives.md').read_text()
    groups = objectives.split('## Groups\n')[1].split('\n## ')[0]
    for name in ('correctness', 'design', 'reliability', 'security', 'testing', 'requirements'):
        assert f'`{name}`' in objectives
        assert len([row for row in groups.splitlines() if row.startswith('|') and f'`{name}`' in row.split('|')[2]]) == 1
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
                 'specFile', 'tasksFile', 'plannerFile', 'modelOutcomesFile',
                 'verifiedAt', 'evidence', 'publication'):
        assert name in shape
    assert '```' not in HANDOFF
    assert all(field not in shape for field in ('graphFile', 'evidenceCommentId', 'closure'))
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
    for value in ('one or more `chorey` agents', 'disjoint write scopes', 'Theory, InlineData, MemberData',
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
    for value in ('also when chore changed nothing', 'via *Pull request*', 'unsupported by the final diff'):
        assert value in final


def test_run_owned_worktrees_and_branches_are_removed_unless_preserved():
    cleanup = (REFS / 'integration.md').read_text().split('## Cleanup\n', 1)[1].split('\n## ', 1)[0]
    for value in ('run-owned local task, chore and integration worktrees and branches',
                  '`ready` or `already-satisfied`', 'Keep blocked work', '`keep worktree`',
                  'integration worktree and its local branch', '`--recoverable`',
                  'delete only its recorded local branch', 'Never force or delete remote branches'):
        assert value in cleanup
    assert FINALIZE.index('Completeness sweep') < FINALIZE.index('**Clean up.**') < FINALIZE.index('write the *Implementation handoff*')
    assert 'request `keep worktree`' in (FACTORY / 'playbooks/feature.md').read_text()


def test_spec_sub_issues_are_ignored_and_only_local_tasks_are_published():
    assert 'Ignore spec sub-issues' in MAIN
    assert 'parent spec with comments using the Issues tactic' in PREPARE
    assert 'Refs: the parent spec only' in PUBLICATION
    assert 'Mark done in `tasks`' in PUBLICATION
    for document in (MAIN, BREAKDOWN, PLANNER_PROMPT, PUBLICATION, (REFS / 'store.md').read_text()):
        assert 'effective-graph' not in document
        assert 'issue tasks' not in document
        assert 'evidenceCommentId' not in document
    assert '## Closure' not in PUBLICATION


def test_workspace_assignment_is_owned_by_integration():
    assignment = PARALLEL.split('## Assign workspaces\n', 1)[1].split('\n## ', 1)[0]
    assert 'entire in-scope graph of one task' in assignment
    assert 'no other writer until the worker exits' in assignment
    assert 'record the assigned branch and absolute path' in assignment
    assert 'Preserve the assignment through rework and resume' in assignment
    assert 'No cherry-pick or separate workspace removal' in PARALLEL
    assert 'Never amend a published commit' in PARALLEL
    assert 'Release workspace' in GRAPH
    resume = (REFS / 'resume.md').read_text()
    assert 'Reconcile workspace assignments' in resume
    for document in (GRAPH, PUBLICATION, IMPLEMENTER_FILE, resume):
        assert 'executionMode' not in document and 'Single-task execution' not in document


def test_inline_planning_preserves_handoff_and_optional_chore():
    assert 'saving `tasks` (new scope) and `planner`' in ANALYSIS
    assert 'localTasks?(object[])' in PLANNER_PROMPT
    assert 'No cleanup needed' in CHORE
    assert 'record investigation and cumulative verification evidence' in PUBLICATION
    assert 'plannerFile' in HANDOFF


def test_pr_writing_rules_belong_to_polish():
    pull_request = PUBLICATION.split('## Pull request\n', 1)[1].split('\n## ', 1)[0]
    assert pull_request.count('`polish` skill') == 1
    assert 'write PR description from the net diff and implementation evidence' in pull_request
    assert 'History tactic' in pull_request
    assert 'Zero bullets is valid' not in pull_request
    assert 'Never one bullet per task or file' not in pull_request
