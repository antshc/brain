# Wayfinder topic types

Root **Not yet specified** holds only concerns too vague to frame as a topic; precise questions/risks belong to typed children even when blocked. Retain uncreated precise proposals in review drafts and pending state; preserve IDs/criteria/evidence on graduation. One unknown may need several work items. Document questions follow the selected mode; never use them as a competing discovery tracker.

| Type | Use when | Execution / completion |
|---|---|---|
| Research | Facts or coarse fog need clarification | AFK cited findings through Research; integrated deciding evidence resolves factual question |
| Experiment | The user must see and react to a concrete runnable artifact | AFK `prototype` generation; HITL prototype approval before integration/closure; inconclusive stays open/blocked |
| Decision (HLD only) | Requirements, preferences or trade-offs need a user choice | HITL Grill; explicit answer and closing sweep; tracker label remains `wayfinder:grilling` |
| Contract design (HLD only) | New/significantly changed interface, inheritance abstraction, invariant/error/ordering/seam choice | AFK `prototype` `code` route generates 3+ runnable interface options with individual Markdown rationales; retain worktree without merge. HITL Choice on same topic, then selected-only merge plus considered-option notes and closure |
| Task (HLD only) | Prerequisite access/data work unblocks a decision | AFK authorized work, otherwise HITL checklist; never implementation of the destination |

Challenge is supporting verification inside an existing issue or root-owned run, **not its own tracking issue**. Record scope, evidence, coverage and pending steps on that owner; propose follow-up issues only for actual discovered work, creating them after Work item approval. It can target the whole document but requires a safe runnable boundary for retained findings. No approval gate: code changes or test execution use an owned result worktree; verified evidence integrates and updates root fog/document automatically. Keep production-source edits out of the incoming payload.

## Rules

- HLD only — Contract test: new/significantly changed contract or inheritance abstraction → Contract design, not Decision. Human Choice remains on the same open issue after Options; release claim while waiting.
- HLD human decisions → Decision; Research mode asks scope/evidence choices directly. Helpers clarify supporting facts automatically; no agent speaks for the user.
- Create issues only after user approval of the proposed batch; approval precedes any Research or evidence dispatch for them.
- Wayfinder runs every helper (Research, Challenge, Prototype, and Grill in HLD mode) in its own session; no wrapper subagent. Each helper spawns its own workers by default; Research spawns its own route agents. Use the Git skill for worktrees where isolation is needed.
- Reassess ownership after every result/answer: only unframeable concerns remain in root fog; precise partial risks and blocked choices stay on their owning topics/proposals/runs. Transfer IDs, criteria and evidence before removing graduated fog; resolutions are indexed in Decisions so far. Reopening preserves the owning question and stable ID.
- A completed helper run does not by itself resolve its parent unknown or imply verified mitigation. No counterexample found establishes only tested coverage.

## Artifact lifecycle

Wayfinder pins integration HEAD and exact outputs. Research uses `docs/research/<initiative-slug>/`; proof evidence uses `docs/prototype/<initiative-slug>/`. Experiment prototypes use owned result worktrees; Challenge uses one for code changes or test execution. Producers do not commit/push. For Experiment prototypes, follow Wayfinder Prototype approval: generated → verified → awaiting approval → approved → integrated. Retain exact payload identity, worktree and open issue/root state until explicit approval; Research and Challenge evidence remain automatic, including Challenge verification patches. Wayfinder owns verified local commits/merges and cleanup after eligible integration, synchronization and all consumers finish. Contract design merges **after user selection**, selected artifacts and considered-option notes only; retain candidates through Choice/review. HLD: no evidence appendices; Research: linked evidence reports. No Confluence subpages/attachments, automatic push or PR.

## Source

- [Wayfinder origin](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
