# Development

## Git Hooks

This repo ships hooks in `.githooks/`. After cloning, activate them once:

```bash
git config core.hooksPath .githooks
```

### pre-commit

Runs [gitleaks](https://github.com/gitleaks/gitleaks) on staged changes and blocks commits containing secrets (AWS keys, GitHub/Copilot tokens, Atlassian tokens, private keys, etc.). Then runs PyMarkdown fixes on staged Markdown, re-stages the fixes, and blocks the commit on remaining errors; files that also have unstaged edits are linted but not auto-fixed. Requires the repository `.venv` with development dependencies. Install gitleaks once:

```bash
v=8.30.1; curl -sSfL "https://github.com/gitleaks/gitleaks/releases/download/v$v/gitleaks_${v}_linux_x64.tar.gz" | tar -xz -C ~/.local/bin gitleaks
```

The hook looks for gitleaks in `git config hooks.gitleaks`, then `PATH`, `~/.local/bin`, `~/go/bin`, `/usr/local/bin` and Homebrew directories. For any other location run `git config --global hooks.gitleaks /path/to/gitleaks`. Setting `GITLEAKS=/path/to/gitleaks` overrides all of these, without fallback.

Rules live in `.gitleaks.toml` (default ruleset plus path allowlist). Suppress a confirmed false positive by adding its fingerprint to `.gitleaksignore` or a `gitleaks:allow` comment on the line. CI re-scans every push and pull request (`.github/workflows/gitleaks.yml`); GitHub push protection is also enabled.

### commit-msg

Blocks commits that use an HPE (`hpe.com`) email address as author or committer, in the commit message, or in a staged file. Set a different address for this repository with `git config user.email <address>`. Git does not run this hook for cherry-picks or rebased commits.

## Markdown and skill checks

Use Python 3.10 or later:

```bash
python3 -m pip install -e '.[dev]'
poe markdown-style
poe markdown-repo
poe markdown
poe quality
python3 .github/scripts/lint_skill_descriptions.py
python3 -m pytest .github/scripts/test_lint_skill_descriptions.py tools/tests/unit/repo_consistency -q
```

Run `.venv/bin/pymarkdown --strict-config fix --recurse --respect-gitignore --exclude '**/_backup/**' --exclude '**/_in-progress/**' --exclude 'docs/kbs/**' --exclude '**/fixtures/**' --exclude 'tests/wf/atlassian/regression/panel-alternatives.md' --alternate-extensions .md,.markdown .` to apply supported formatting fixes; review the diff before committing.

`pyproject.toml` configures PyMarkdown syntax and formatting. Emphasis uses asterisks, such as `*Avoid*`; strong emphasis uses `**`. Table cells retain their existing padding; `.github/scripts/check-markdown.py` requires separator rows without spaces, such as `|---|---|`. MD060 is disabled because it also enforces cell padding. MD041 and MD025 are disabled globally: Markdown files may omit a title or contain multiple H1 headings. Existing headings are preserved; linting does not add titles. Use bold labels ending with a colon, such as `**Actions:**` or `**Optional:**`, for short blocks that do not need headings. Archived folders, dependencies, and captured regression fixtures are excluded. Template-only parser exceptions use `tool.pymarkdown.plugins.per-file-ignores` in `pyproject.toml`. New standalone documents follow the root rules.

The local-link check parses Markdown links, images, and reference definitions, including route-to-playbook links. It skips code, URLs, anchors, absolute runtime paths, and templated destinations; it does not validate remote availability or cross-file heading fragments. Exact example and installation-time destinations are documented in `.github/scripts/markdown-link-exceptions.json`; add an exception only when the destination is intentionally unavailable in this checkout.

Skill validation checks YAML front matter across tracked skills, WF description length, trigger overlap, redirects, required agent metadata, and skill invocations. Description quality checks retain their WF scope.

### Require checks before merging

After the workflow has run once, open **Settings → Rules → Rulesets**, create or edit the rule targeting `main`, and enable **Require status checks to pass**. Select **Markdown lint**, **Skill validation**, and **Python tests**, then save the ruleset.

All three checks run for every PR targeting `main` and for merge queues. Keep their job names stable and avoid workflow path filters or branch-name conditions that skip required checks. Workflow files provide the checks; repository rules enforce the merge gate.
