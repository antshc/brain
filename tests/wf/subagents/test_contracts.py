from __future__ import annotations

import re
from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / "plugins/wf/skills"
SUBAGENTS = REPO / "plugins/wf/install/assets/subagents/SKILL.md"


def test_subagents_owns_model_selection_and_every_role_row():
    skill = SUBAGENTS.read_text()
    assert not (SKILLS / "subagents").exists()
    frontmatter = skill.split("---", 2)[1]
    assert "run subagents" in frontmatter
    assert "| codey |" in skill
    assert "wf:" not in skill
    assert "| implementer |" not in skill
    for retired in ("Arena", "## Dispatch", "Swarm", "## Fresh subagents"):
        assert retired not in skill, retired
    assert "| how |" in skill
    consumers = {
        "research/SKILL.md": "why",
        "challenge/SKILL.md": "adversary",
        "sketch/SKILL.md": "brainy",
        "swarm/references/analysis.md": "planner",
        "prototype/playbooks/code.md": "prototype designers",
        "swarm/SKILL.md": "codey",
        "review/playbooks/code.md": "code reviewer",
    }
    for path, role in consumers.items():
        assert f"| {role} |" in skill, role
        text = (SKILLS / path).read_text()
        assert "| Role | Value |" not in text, path
        assert "`subagents` skill" in text, path

    role_rows = "\n".join(line for line in skill.splitlines() if line.startswith("| ") and line.split("|")[1].strip() not in {"Role"})
    valid_models = {
        "claude-haiku-5.5", "claude-sonnet-5.5", "gpt-6-luna",
        "gpt-6.1-sol", "mai-code-2", "mai-code-2-flash",
    }
    configured_models = {
        model
        for line in role_rows.splitlines()
        for model in re.findall(r"(?:claude|gpt|grok|gemini|mai)-[a-z0-9.-]+", line)
    }
    assert configured_models == valid_models
    assert "| codey | mai-code-2 medium | claude-sonnet-5.5 medium | |" in skill
    assert "| how | claude-haiku-5.5 high | mai-code-2 medium | long_context |" in skill
    assert re.search(r"^\| code reviewer \| \S+ high \| \S+ high \|", skill, re.MULTILINE)
    for agent in ("how", "codey"):
        frontmatter = (SKILLS.parent / f"agents/{agent}.agent.md").read_text().split("---", 2)[1]
        assert not re.search(r"^(model|reasoningEffort):", frontmatter, flags=re.MULTILINE)

    for path in (REPO / "plugins/wf").rglob("*.md"):
        text = path.read_text()
        configured_models = set(re.findall(r"\b(?:claude|gpt|grok|gemini|mai)-[a-z0-9.-]+\b", text))
        if path != SUBAGENTS:
            assert not configured_models, (path, configured_models)
        assert not re.search(r"\]\((?:[^)#]*/)?models\.md(?:#.*)?\)", text), path
        assert not re.search(r"\bArena\b|arena-agents|cross-judge", text), path


def test_challenge_adversaries_prove_their_own_findings():
    skill = (SKILLS / "challenge/SKILL.md").read_text()
    assert "Load and follow the `challenge` skill" not in skill
    assert "`git` skill: create one detached worktree per target" in skill
    assert "Rerun each finding's command" in skill
    assert "one adversary per target" in skill.lower()
    assert "adversaries=" not in skill
    assert "Prove each finding with a run against the real code" in skill


def test_architect_spawns_exactly_one_brainy_without_judge():
    playbook = (SKILLS / "sketch/SKILL.md").read_text()
    brainy = (SKILLS / "sketch/agents/sketch.md").read_text()
    assert "*Use `subagents` skill: spawn exactly one `brainy` agent to produce the design sketch.*" in playbook
    assert "judge" not in playbook.lower()
    assert "Deep modules" not in playbook
    for name in ("Exhaust the design space", "Model the domain", "Type system discipline"):
        assert f"`{name}`" in brainy, name
    assert "Generate exactly one complete whole-shape design" in brainy
    assert "Do not draft, compare, or retain alternatives" not in brainy


def test_swarm_planner_is_a_brainy_subagent():
    analysis = (SKILLS / "swarm/references/analysis.md").read_text()
    assert "*Use `subagents` skill: spawn exactly one `planner` agent to analyze the task graph.*" in analysis


def test_research_preserves_why_and_routes_system_evidence_to_codebase():
    skill = (SKILLS / "research/SKILL.md").read_text()
    for reference in ("how/how.md", "how/explorer-prompt.md", "how/report.md",
                      "why/why.md", "why/atlassian.md", "web/web.md", "web/aws.md"):
        assert f"]({reference})" in skill
        assert (SKILLS / "research" / reference).is_file()
    assert "Why depth" in skill
    assert "At anchor depth, deliver the anchor and stop" in (SKILLS / "research/why/why.md").read_text()
    assert "## Routing" in skill
    how = (SKILLS / "research/how/how.md").read_text()
    assert "system/system-inspection.md" not in skill
    assert "`how`" in how and "`explainy`" not in how
    assert "## Delivery" in skill


def test_review_loads_playbooks_by_route():
    root = SKILLS / "review"
    skill = (root / "SKILL.md").read_text()
    playbooks = ("address", "blast-radius", "code", "hitl", "tests-gap")

    assert "name: review\n" in skill
    assert "Read only the selected playbook" in skill
    assert "ask which outcome" in skill
    for route in playbooks:
        assert f"| `{route}` |" in skill
        assert f"](playbooks/{route}.md)" in skill
        assert (root / f"playbooks/{route}.md").is_file()
    for retired in (
        "address-pr", "blast-radius", "review-architecture", "review-feat",
        "review-fix", "review-hitl", "test-gaps",
    ):
        assert not (SKILLS / retired / "SKILL.md").exists()


def test_review_impact_and_tests_keep_their_analysis_contracts():
    root = SKILLS / "review/playbooks"
    impact = (root / "blast-radius.md").read_text()
    assessment = (root / "tests-gap.md").read_text()
    assert re.findall(r"\*(?:Use|Run|Follow) `([a-z-]+)` skill\b", impact, flags=re.IGNORECASE) == [
        "research", "research", "challenge", "research", "challenge", "polish",
    ]
    for action in ("asking only for code, commit, and PR context", "**How** (`Route: How`", "`polish` skill: route `findings`, tighten blast-radius report prose"):
        assert action in impact
    assert "Prove every claim" in impact
    for name in ("blast-radius-proof-framing.md", "blast-radius-report.md"):
        assert f"../references/{name}" in impact
        assert (root.parent / "references" / name).is_file()
    assert "MUST NOT" in assessment and "edit production code or tests" in assessment
    assert "Seam / assertion quality" in assessment
    assert "Every gap names input/setup, expected observable result, test level, and priority" in assessment


def test_pr_review_routes_share_diff_acquisition_and_preserve_posting_contracts():
    root = SKILLS / "review"
    for route in ("code", "hitl"):
        playbook = (root / f"playbooks/{route}.md").read_text()
        assert "*Use `github` skill: read pull requests and review evidence*" in playbook
        assert f"using Pull requests, Diff, {route.upper() if route == 'hitl' else route.title()} setup" in playbook
        assert "../../github/" not in playbook
        assert f"](../references/posting.md#{route})" in playbook

    github = SKILLS / "github"
    assert "](tactics/pull-requests.md)" in (github / "SKILL.md").read_text()
    assert "](../references/fetch-diff.md)" in (github / "tactics/pull-requests.md").read_text()
    diff = (github / "references/fetch-diff.md").read_text()
    assert diff.count("## Build the per-file diff") == 1
    assert "fresh detached review worktree" in diff
    assert "GH_TOOL pr checkout" in diff
    assert "_manifest.tsv" in diff
    hitl = (root / "playbooks/hitl.md").read_text()
    assert hitl.index("**3. Human approval:**") < hitl.index("On approval (1 or 2): follow [Posting]")
    posting = (root / "references/posting.md").read_text()
    assert "Require explicit human approval" in posting
    assert "current PR head and base" in posting
    address = (root / "playbooks/address.md").read_text()
    assert 'GH_TOOL review discussion' in address
    assert (SKILLS / "github/tactics/reviews.md").is_file()
    assert all(path.is_file() for path in (root / "references").iterdir())


def test_research_roles_share_models_and_require_task_titles():
    skill = SUBAGENTS.read_text()
    for role in ('why', 'web'):
        assert f'| {role} | claude-haiku-5.5 high | mai-code-2 medium | |' in skill
    assert 'task-specific title for every subagent spawn' in skill
    for retired in ('codebase', 'whyy', 'weby'):
        assert f'| {retired} |' not in skill


def test_subagents_owns_agent_type_and_invocation_style():
    skill = SUBAGENTS.read_text()
    assert "Agent type `default` means skill-capable `general-purpose`" in skill
    assert "| how | claude-haiku-5.5 high | mai-code-2 medium | long_context | how |" in skill
    assert "| codey | mai-code-2 medium | claude-sonnet-5.5 medium | | codey |" in skill
    assert "| librarian | same as how | | | default |" in skill
    assert "| planner | same as brainy | | | default |" in skill
    for role in ("ui designer", "investigator", "worker"):
        assert f"| {role} | inherit-parent | | | default |" in skill
    assert "only if the runtime confirms Codey is unavailable before the worker starts" in skill
    assert "Failed, incomplete or invalid results → caller rework, not agent-type fallback" in skill
    assert "Unknown roles use the default agent type and harness model settings" in skill
    syntax = (REPO / "skills/productivity/craft/references/syntax.md").read_text()
    assert "*Use `subagents` skill: spawn `agent-name` agent to describe the task.*" in syntax
    for path in (*SKILLS.rglob("*.md"), *(SUBAGENTS.parent.parent / "factory-mode").rglob("*.md")):
        if {"_backup", "_in-progress"} & set(path.parts):
            continue
        text = path.read_text()
        assert "`general-purpose`" not in text, path
        assert "route `Model selection`" not in text, path
        assert "route `Ordered panels`" not in text, path
        for line in text.splitlines():
            if "*Use `subagents` skill:" in line:
                assert re.search(r"\*Use `subagents` skill: spawn (?:[^*]* )?`[^\n`]+` agent\b", line), path
