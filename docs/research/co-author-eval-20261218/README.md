# Co-author eval archive

Preserved on 2026-12-18 for comparison after `antshc/brain#433` merges.

- Baseline skill: `709e10d5101a447084a4a26f0357a4d486605cac`.
- Candidate skill: `81313caf990bfb3464961d7fbba4fb466493c081`.
- Candidate source PR: [antshc/brain#433](https://github.com/antshc/brain/pull/433).
- Primary review artifact: [co-author-review.md](co-author-review.md).
- Original generated comparison: [comparison.md](comparison.md).
- Full skill snapshots: [baseline/co-author](baseline/co-author) and [candidate/co-author](candidate/co-author).
- Raw generated outputs: [baseline/outputs](baseline/outputs) and [candidate/outputs](candidate/outputs).
- Blind review copies: [blind/index.md](blind/index.md).

## Observed results

- Contract suite: 26 passed.
- Affected work-item contracts after fixes: 8 passed.
- Eval cases: 23 per arm, 46 generated documents.
- Literal checks: baseline 21/23; candidate 22/23.
- Candidate skill resources read: 45.4% fewer bytes.
- Candidate combined output: 3.9% smaller.

The remaining literal failure in both arms is `bottom-line`; the baseline also misses the Story Feature and Functional slice fields fixed by the candidate. Difference percentages are character-level Levenshtein distance and not a semantic-quality score. This archive records one run per arm, so it does not measure model noise.

## Use after the current branch merges

1. Open [co-author-review.md](co-author-review.md) for the consolidated report.
2. Compare [baseline/co-author](baseline/co-author) with [candidate/co-author](candidate/co-author).
3. Compare paired files under `baseline/outputs/` and `candidate/outputs/`.
4. Use [blind/index.md](blind/index.md) when a blind semantic review is needed.

The archived output JSON excludes local Copilot session IDs. `manifest.json` records the pinned revisions and SHA-256 hashes for the archived skill snapshots.
