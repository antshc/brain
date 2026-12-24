# Skills

Standalone Copilot agent skills. Each folder contains a `SKILL.md` and optional scripts.

## Install a skill

Preview before installing:

```bash
gh skill preview antshc/brain engineering/<skill-name>
```

Install a specific skill:

```bash
gh skill install antshc/brain engineering/<skill-name>
```

Install all skills interactively:

```bash
gh skill install antshc/brain
```

## Update

```bash
gh skill update --all
```

## Use a skill

Copilot picks the skill automatically based on your prompt and the skill's description.
To invoke explicitly: `Use the /<skill-name> skill to ...`

## Kickstart

[kickstart](kickstart/README.md) bootstraps or aligns Python projects, React TypeScript frontends and mixed monorepos with repository-local tooling and quality gates, and configures standalone Behave e2e suites.

## Copilot

[copilot](copilot/SKILL.md) sketches types, signatures, and module structure before implementation without delegation, with self-contained sharpening and a default human checkpoint.

## To Spec

[to-spec](to-spec/SKILL.md) turns the current conversation into a spec saved as Markdown in the session folder and replies with its path. Adapted from [mattpocock/skills `to-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md).
