# Wording and precision

Rules for agent-facing documents: `SKILL.md` and bundled files, `*.agent.md`, instructions, `.crew/` conventions. Repository overrides win.

## Wording

- **Rule first.** Action first; reason only when it changes interpretation or application.
- **Terse.** No filler; sacrifice grammar for concision. Assume a capable model: delete what it already knows. **No-op test:** delete any sentence that does not change default behavior.
- **Imperative, active.** Read, Run, Report; name the actor when not the agent.
- **Observable.** "Run affected tests and report results", not "make sure it works".
- **Consistent.** One term per concept; one meaning in one place; replace duplicates with pointers.
- **Positive.** State desired behavior; keep prohibitions for hard guardrails, paired with the desired behavior.
- **Normative.** **MUST**/**MUST NOT** for hard rules only; plain imperative for steps; **Prefer**/**SHOULD** for defaults.
- **Leading words.** Anchor behavior with a familiar word (*red*, *tight* loop, *relentless*); repeat the word, not its explanation. Weak words (*be thorough*) are no-ops.
- **Example first.** Prefer a minimal template over less descriptive rules; prefer a minimal example over both. Delete redundant rules and rules that add no constraint to the output. Put necessary extra output instructions in one `<!-- @: … -->` sentence.
- **Format.** One physical line per paragraph, bullet, or table cell. Cite sections by title without `#`. No time-sensitive facts unless dated.

| Weak | Precise |
|---|---|
| Consider running tests | Run the relevant tests |
| Handle missing dependencies | If the dependency is unavailable, report the blocker |
| Read documentation | Read `references/aws.md` when targeting AWS |
| Find the most important issue | Continue after the first finding |
| Always suggest improvements | Return "No findings." after a complete pass |
| Guess what changed | If the target cannot be inspected, report "incomplete" and the missing evidence |

## Precision

- Critical rule → constraint, mechanism, rationale if non-obvious, failure behavior; prohibit plausible substitutions explicitly.
- **Failure policy** per critical step: **fail closed** (mandatory mechanism: stop, report), **controlled fallback** (name the alternative), **graceful degradation** (finish independent parts; never claim full success).
- **Degrees of freedom** by risk: exploration and design high (objective, criteria); implementation and testing medium (contracts, required checks); migration and destructive operations low (exact sequence, authorization, safeguards).
- **Gotchas** section only for external tool, API, or platform quirks the agent cannot discover.

## Syntax legend

| Syntax | Meaning |
|---|---|
| **bold** | Required rule, label, warning |
| *italic* | Skill invocation |
| `@camelCase` / `set @x to …` | Agent-resolved value / runtime assignment |
| `{{camelCase}}` / `{{x\|hint}}` | Placeholder / placeholder with field guidance |
| `<!-- @: … -->` | Hidden one-line template directive |
| `[optional]` | Optional input |
| `a \| b` | Allowed values |
| `` `literal` `` | Fixed command, path, value |
| `$snake_case` / `$UPPER_SNAKE_CASE` / `${UPPER}` | Shell local / environment / braced variable |
