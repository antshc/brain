from __future__ import annotations

import re
from pathlib import Path


REPO = Path(__file__).resolve().parents[3]
SKILLS = REPO / "plugins/wf/skills"
SUBAGENTS = REPO / "plugins/wf/install/assets/subagents/SKILL.md"


def test_subagents_owns_model_selection_and_profiles():
    skill = SUBAGENTS.read_text()
    assert not (SKILLS / "subagents").exists()
    frontmatter = skill.split("---", 2)[1]
    assert all(term in frontmatter for term in ("spawning", "launching", "delegating", "parallel workers"))
    profiles = skill
    rows = {}
    for line in profiles.splitlines():
        if line.startswith("| ") and not line.startswith("| Profile"):
            profile, names, value, fallback = (cell.strip() for cell in line.strip("|").split("|"))
            rows[profile] = (set(names.split(", ")), value, fallback)
    assert rows == {
        "lookup": ({"how", "why", "web", "explore"}, "claude-haiku-5.5 high", "mai-code-2 medium"),
        "coder": ({"codey"}, "mai-code-2 medium", "claude-sonnet-5.5 medium"),
        "reasoner": ({"brainy", "adversary", "reviewer", "chorey"},
                     "claude-sonnet-5.5 high", "gpt-6.1-sol high"),
    }
    assert "explicit profile for any agent name" in skill
    assert "All agents default to `long_context`" in skill
    assert "Explicit caller settings win" in skill
    assert "task-specific title for every subagent spawn" in skill
    assert "3–7 words, action verb first, no agent name or profile prefix" in skill
    assert "same profile for a registered agent and its default-type replacement" in skill
    assert "Default agent type: skill-capable `general-purpose`" in skill
    assert "peer diversity" in skill and "equal probability" in skill
    assert "Ordered panels" not in skill and "prototype designer" not in skill
    for route in ("code", "ui"):
        assert "`brainy` agent" in (SKILLS / f"prototype/playbooks/{route}.md").read_text()
    assert "swarm chore" not in skill
    consumers = {
        "research/SKILL.md": "lookup",
        "challenge/SKILL.md": "reasoner",
        "sketch/SKILL.md": "reasoner",
        "swarm/references/analysis.md": "reasoner",
        "swarm/SKILL.md": "coder",
        "review/playbooks/code.md": "reasoner",
        "review/references/investigation.md": "lookup",
        "prototype/playbooks/code.md": "reasoner",
        "prototype/playbooks/ui.md": "reasoner",
        "polish/playbooks/bug.md": "lookup",
        "polish/playbooks/toi.md": "lookup",
        "architecture-records/SKILL.md": "lookup",
        "architecture-records/playbooks/define-concept.md": "lookup",
        "architecture-records/playbooks/concept.md": "lookup",
        "show-me-your-work/SKILL.md": "reasoner",
    }
    for path, profile in consumers.items():
        text = (SKILLS / path).read_text()
        assert f"*Use `subagents` skill: select `{profile}`" in text, path
        assert "general-purpose" not in text, path
    assert "*Use `subagents` skill: select model settings" in (SKILLS / "review/playbooks/hitl.md").read_text()
    assert "select `reasoner` profile for `chorey`" in (SKILLS / "swarm/SKILL.md").read_text()
    assert not (SKILLS.parent / "agents/how.agent.md").exists()
    frontmatter = (SKILLS.parent / "agents/codey.agent.md").read_text().split("---", 2)[1]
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
    assert "one `adversary-<id>` agent per target" in skill.lower()
    assert "adversaries=" not in skill
    assert "Prove each finding with a run against the real code" in skill


def test_architect_spawns_exactly_one_brainy_without_judge():
    playbook = (SKILLS / "sketch/SKILL.md").read_text()
    brainy = (SKILLS / "sketch/agents/sketch.md").read_text()
    assert "exactly one `brainy` agent" in playbook
    assert "judge" not in playbook.lower()
    assert "Deep modules" not in playbook
    for name in ("Exhaust the design space", "Model the domain", "Type system discipline"):
        assert f"`{name}`" in brainy, name
    assert "Generate exactly one complete whole-shape design" in brainy
    assert "Do not draft, compare, or retain alternatives" not in brainy


def test_swarm_planner_uses_reasoner_profile():
    analysis = (SKILLS / "swarm/references/analysis.md").read_text()
    assert "`brainy` agent" in analysis
    assert "select `reasoner` profile for `brainy`" in analysis


def test_research_preserves_why_and_routes_system_evidence_to_codebase():
    root = SKILLS / "research"
    skill = (root / "SKILL.md").read_text()
    for reference in ("playbooks/how.md", "playbooks/why.md", "playbooks/web.md",
                      "references/thorough.md", "references/cloud.md"):
        assert f"]({reference})" in skill
        assert (root / reference).is_file()
    assert "Anchor depth" in (root / "playbooks/why.md").read_text()
    assert "## Routing" in skill
    how = (root / "playbooks/how.md").read_text()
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


def test_research_roles_share_profile_and_require_task_titles():
    skill = SUBAGENTS.read_text()
    assert "| lookup | how, why, web, explore | claude-haiku-5.5 high | mai-code-2 medium |" in skill
    assert "task-specific title for every subagent spawn" in skill
    for retired in ("codebase", "whyy", "weby"):
        assert f"| {retired} |" not in skill
