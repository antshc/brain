# Polish comparison eval

Run manually. Requires Python 3.12+, Git history containing the baseline, and an agent adapter or fresh manual agent sessions. CI runs its normal contract tests without running this eval.

## Prepare and collect

1. From the repository root, run `python3 tests/wf/polish/evals/compare.py prepare /tmp/polish-eval`. Supply `--baseline SHA` to intentionally override the pinned baseline. The destination must be new. The manifest records both revisions, the case digest, and hashes of the complete skill snapshots.
2. Keep the model, settings and permissions identical across arms. In each fresh session, expose only that arm's skill folder (`co-author` for the pinned baseline, `polish` for the candidate). Replace `{{skillName}}` in the case prompt with that folder name. Use only the local case files, where present. Keep the opposite arm, check rubric and production skill installation outside the session. Do not publish or send anything.
3. Save a JSON record to `baseline/outputs/<id>.json` or `candidate/outputs/<id>.json`. Use the actual authored Markdown in `output` and observed session evidence for the other fields. Use `null` for unobserved reads or writes, and omit `route` if unobserved. A `null` route means the skill was not activated.

```json
{
  "route": "message",
  "reads": ["SKILL.md", "styles/communication.md", "styles/tighten.md"],
  "writes": [],
  "output": "Can Data verify the checkout migration by Thursday?"
}
```

For scripted collection, supply your existing agent adapter as an absolute command, for example `python3 tests/wf/polish/evals/compare.py run /tmp/polish-eval /abs/path/adapter`. The runner invokes it without a shell in a fresh temporary directory per case and arm. Its stdin is the case request with the skill name filled in. It must expose the folder containing `SKILL.md` to an isolated agent and return the JSON record on stdout. Use stderr for transcripts or diagnostics. Include observed skill-relative read paths. The runner also records workspace changes when a writes trace is present. Existing records are skipped.

## Compare

Run `python3 tests/wf/polish/evals/compare.py compare /tmp/polish-eval`. Open `blind/index.md` before `comparison.md` or `blind-key.json`. Score each arm from 0 to 2 on factual fidelity, clarity, and concision. A literal or side-effect regression takes precedence over style. Mark missing transcript evidence unverified. Use the case's review items to assess requirements the literal checks cannot prove.

The labeled report links exact Markdown outputs and diffs and includes short paired excerpts and unique skill bytes read when recorded. It distinguishes missing output and unverified traces from passing literal checks. Share the output folder with the reviewer. Keep eval copies and generated outputs outside the production skill and repo.
