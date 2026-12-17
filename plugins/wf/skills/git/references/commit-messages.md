# Commit messages

- Ordinary: `type(scope): imperative summary`, scope optional. Type and scope are lowercase. Use `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or another meaningful type.
- Keep rationale and evidence in the body. Preserve `BREAKING CHANGE:` footers.
- Authorized WF task commit: `ccode(<INITIATIVE_ID> <owner/repo#number>): <summary>`. Record paths, decisions, verification and risks in body. Workers recognize subjects with `^ccode\([^)]*\):`.
- Squash: conventional PR title without leading `[INITIATIVE_ID]` marker. Preserve breaking-change footer.
- *Run `co-author` skill: route `github`, edit commit message body.* Keep the required subject unchanged.
