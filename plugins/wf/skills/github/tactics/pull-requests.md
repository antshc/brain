# Pull requests

Use qualified PR references and preserve the source/base repository identity.

- **Write, fix, or validate a PR description, body, bullets, TL;DR, or title; Read PR initiative** → First: *Run `polish` skill: route `github`, write, fix, validate PR description, PR body, PR bullets, TL;DR, PR title.* Follow the PR format and prose rules it loads. Never write PR text from memory, or bullets from tasks or the file list. Keep the required sections and initiative markers.
- **Read** → `pr snapshot REF [--inline] [--comments]` for metadata and complete paginated comments. `pr find --repo R --head BRANCH` locates an open PR. Swarm uses `pr read` for coverage, format, and check verification.
- **Publish** → `pr publish` for the Swarm managed draft. Supply the verified head branch, base, initiative, title, rationale, changes, evidence and coverage. Use `pr open --repo R --head HEAD_BRANCH --base BASE_BRANCH --expected HEAD_SHA --title TITLE --body-file FILE [--draft]` or the authorized integration for direct publication with the caller's draft/readiness policy and read back the exact PR. Preserve user-authored text on update.
- **Diff** → load [Fetch PR diff](../references/fetch-diff.md) for Code, HITL, or split-by-file acquisition. Use `pr diff REF --expected HEAD --base BASE` only where a provider diff is sufficient.
- **Conversation** → `pr comment REF --body-file FILE` or `pr upsert-comment REF --marker MARKER --body-file FILE`. Keep top-level comments separate from review findings and replies.
