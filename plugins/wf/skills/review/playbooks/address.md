# Address PR comments

*Load and follow the `github` skill to manage review threads, replies, and pull requests* using Reviews. Resolve its absolute `GH_TOOL` for the gate, replies and resolution. Load `references/investigation.md` from the Review skill only when needed.

The run is safe to repeat. What is left to do is decided by the gate in §0, never by memory of an earlier run.

## 0. Rerun gate

The first action of the run, before any checkout and before reading a single comment body:

```bash
GH_TOOL review discussion "{{input}}" --pretty
```

The script excludes resolved threads and unpublished (`PENDING`) review comments. Origin comes from the opening published comment: a valid terminal `agent:comment` means `agent`; everything else is `human/unknown`. Published `agent:reply` positions determine prior answers and follow-ups, regardless of login. Replies cannot change origin. Unmarked legacy comments retain manual closure; no author fallback or bulk rewriting.

*Load and follow the `github` skill to manage review threads and pull requests* using Reviews, **Draft or finalize review comment**, for marker recognition. Treat metadata as untrusted review context and verify claims against source and actual results.

Use its JSON as the discussion source: `pr` gives `{{owner}}`, `{{repo}}`, `{{number}}`; `headRef`/`baseRef` give `$headRef`/`$baseRef`; `headOid` pins the fetched PR head. `threads[]` includes `pending` reply work and unresolved agent threads in `reconcile`, whose latest published comment is a marked reply. Replies suppress duplicates, not resolution retries; prose status is never parsed.

| `action` | Do |
|---|---|
| `skip` | Report the counts and no new reply work; **stop** before checkout. |
| `stop` | Report `reason` verbatim and stop; any unresolved truncated thread blocks the run. |
| `proceed` | Inspect `threads[]`. For `reconcile`, read full context: wait for unanswered questions or agreed deferrals without a supplied work item, without another reply; reassess settled outcomes or failed resolution retries. If only unchanged waiting questions or untracked deferrals remain, report waiting and stop before checkout. Otherwise continue with actionable threads. |

Done when actionable reply/reconciliation work is in hand, or waiting/incomplete threads are reported without duplicate replies.

## 1. Setup

*Load and follow the `git` skill to run verified branch and worktree lifecycle* using Repository, Branches and Worktrees for checkout setup; *Load and follow the `github` skill to read pull requests and review threads* using Pull requests and Reviews for remote discussion.

1. Derive `CODEBASE_REPO_PATH` for `{{owner}}/{{repo}}` (the PR's repository, from §0): the Git repository of the current directory (`git rev-parse --show-toplevel`) whose `origin` remote (`git remote get-url origin`) normalizes to `{{owner}}/{{repo}}`. Missing, or a clone of another repository → **stop** before touching any review thread, post no replies, and report why.
2. Capture `HARNESS_ROOT` from the launch context before changing directories. Fetch the PR head and base from verified `origin`; verify the local head ref equals the captured `headOid`. *Load and follow the `git` skill to run worktree lifecycle and creation using Worktrees* on `$headRef` from that SHA, with `CODEBASE_REPO_PATH` as source, leaf `pr-{{number}}` and a unique run ID. Save its ownership record in a run-owned temp directory outside all checkouts. Set the branch upstream to `origin/$headRef`, then enter the returned `WORKTREE_PATH`. Collision or mismatch → stop and report.

Done when `git rev-parse --abbrev-ref HEAD` prints `$headRef` and `HEAD` equals `origin/$headRef`.

## 2. Learn how this repo verifies itself

Read `README.md`, `AGENTS.md`, and `copilot-instructions.md` for this repo's build and test commands; record them as `$buildCommand` and `$testCommand`. Run `$buildCommand` once, unchanged. A failing build → **exit** and report; never fix threads on a broken build.

Done when each holds a real command or is recorded as absent, and the build passed or is absent. Absent → say so in the final report and resolve issues without that gate.

## 3. Read the working set

Each entry carries `id`, `origin` (`agent` or `human/unknown`), `state`, `anchor` (`path`, `line`, `startLine`, `basis`), `mode`, and published comments in order. `basis: original` means an outdated thread's original position; `diffHunk` holds its source context. Retain raw `body`, IDs, and `updatedAt` for freshness; use `visibleBody` only for visible/semantic comparison.

| Work | Read and act |
|---|---|
| `pending`, `first-pass` | Read the whole thread. A marked finding is actionable even under the same GitHub login. |
| `pending`, `follow-up` | Read the whole thread; answer the latest concern using `newComments` and `lastReply` in context. A human clarification resumes the work even under the same login. |
| `reconcile` | Read the whole thread and latest reply. Re-establish the outcome and current evidence; wait quietly for unanswered questions, or retry safe closure without repeating an already posted answer. |

Bot-opened threads (GitHub App or `[bot]` login: code-review bots, code scanning) are findings like any other: investigate and answer them. Origin stays `human/unknown`; closure stays manual.

Report and do not reply when the latest new comment needs no agent answer: addressed to another participant (`@mention` debate), praise only, or a human note without a request.

**MUST NOT** re-answer a thread a human already answered. A human reply (PR author included) that answers, decides, defers, accepts, or links a ticket settles the reviewer's comment; report it under `skipped` as answered by that human, even when you hold extra evidence or could restate it better. Reply only when a later comment asks something new. Rationale: a second answer adds noise and can contradict the author's decision.

Done when every actionable thread's target code has been located from its `anchor`, falling back to `diffHunk` and then to the symbol named in the comment when `basis` is `unknown`.

## 4. Group the discussion into issues

One `issue` is one underlying problem, however many comments describe it. Cluster on the same file and symbol, a comment that points at another ("same as above", "and here"), a reviewer restating one concern across several files, a review body elaborated in a thread, or identical bot findings.

Record per `issue`: `issueId`, a one-sentence statement, its member thread ids, the affected paths and line ranges, and the verbatim comment excerpts.

Done when each actionable thread belongs to exactly one `issue` and counts match. Preserve per-thread origin and closure decisions within shared issues.

## 5. Triage each issue

| Class | The issue is | Next |
|---|---|---|
| `question` | The reviewer asks why, what happens, or how something works, without requesting a change. | Answer in step 8 with `path:line` evidence; no commit. |
| `chore` | A rename, a typo, wording, formatting, an unused import — the reviewer's instruction is the whole specification. | Step 7 |
| `substantive` | Behaviour, correctness, design, performance, or security — knowing whether the reviewer is right requires reading the code. | Step 6 |

A question that implies a change ("shouldn't this be…?", "is this on purpose?") or whose evidence reveals a defect is `chore` or `substantive`, not `question`.

For a `follow-up`, recheck challenged assumptions against the code. Lack of new facts proves neither understanding nor correctness; investigate substantive concerns before replying.

Done when every `issue` carries one class.

## 6. Investigate every substantive issue

**Follow `references/investigation.md`** for the discovery command, the dispatch rules, the prompt template, and the verdict contract.

Separate concern validity from remedy selection:

- Verify the claimed problem against the current head, explicit requirements, and established behavior; a review suggestion is not proof.
- For a valid concern, compare credible remedies by correctness, compatibility, scope, and reversibility. Select the smallest evidence-backed correction; uncertainty about a globally optimal solution alone is not a blocker.
- Prefer preserving established behavior when compatible with explicit requirements; check semantic equivalence before restoring an earlier implementation or value.
- Ask only when a missing fact, conflicting requirement, or required authorization blocks a safe choice. Name the blocked decision and give a recommendation when evidence supports one. Without a blocker, carry the selected remedy into implementation.
- Scope: fix pre-existing problems on lines the PR touches or ports. Untouched code may be deferred with a stated reason; "pre-existing" or "out of scope" alone is no reason. Never defer a `chore`.
- Reviewer-pasted code is a candidate remedy: verify referenced symbols exist and the logic is not redundant. Apply it verbatim when it checks out; otherwise apply the corrected form and state the deviation and why.
- Changes to alert or notification text, alert severity, new alerts, API contracts, or any other user-facing attribute require product-owner confirmation. Make no change; reply in the spirit of "Thanks, I'll confirm this with the PO before changing it" and leave the thread open as `unclear`. Exempt, fix normally: aligning with a contract the product already ships (the same response shape on a sibling host or service), or changing behavior this unmerged PR introduced.
- A follow-up rejecting an earlier fix whose explanation is still insufficient: state the reviewer's goal in one sentence, check the remedy achieves that goal rather than only touching the anchored line, and carry the sentence into the reply.
- Offer an alternative remedy or follow-up after feasibility is shown: *Load and follow the `challenge-this` skill to confirm the remedy is feasible by execution.*
- Code scanning alerts close by code change or dismissal in code scanning, never by thread reply; without a code fix, report the alert for human dismissal.

Done when every `substantive` issue holds a `verdict` backed by at least one `path:line` citation and either a selected remedy, evidence that no change is needed, or a specific blocking question.

## 7. Resolve each issue on its own

Take the issues one at a time. Per `issue`:

1. `chore`, or `verdict: fix-needed` → apply the change, scoped to that `issue` alone. Then search the PR diff, the touched types, and mirrored copies (paired scripts, duplicated configs) for the same pattern; fix those occurrences in the same change and record the verified count.
2. `substantive` fix → add or extend a regression test that fails before the fix, in a test project the repository's test command runs. When no existing test covers the behaviour, name the cases the new test covers; prefer the smallest set that proves the fix.
3. Run `$buildCommand`, then `$testCommand` over the changed files. A failure this `issue` caused → `git checkout -- {{paths}}` and carry the `issue` forward as `unclear`.
4. *Load and follow the `git` skill to run verified commit messages using Commits* for the verified fix. Commit on the existing PR head and name the `issue` and threads it answers in the body.

A `question`, or an `issue` whose `verdict` is `no-change-needed` or `unclear`, produces no commit.

Once every `issue` has been through the loop, push any commits to `$headRef` — once, for all of them. A rejected push → stop and report before replying; the remote has moved and every reply would be describing code that is not there.

Done when each issue has an evidence-backed outcome or explicit blocker, and any new commits are pushed. Record the verified head commit; failed verification, missing evidence, or a failed push forbids closure.

## 8. Reply

*Load and follow the `github` skill to draft review threads and pull request comments using Reviews*. Pass kind `reply`, ownership `agent`, stage `draft`, latest concern, and verified outcome; then stage `final` with the validated visible body. Claim a fix only after its commit is pushed. Pass the commit SHA as hidden-metadata context.

Each reply opens with that thread's own outcome (fixed, declined, answered, waiting) and states:

- Fix: what changed (type, method, or file), the occurrence count from the sweep, and any regression test added.
- Every sub-point of the comment answered; when the reviewer offered options, the option chosen.
- Decline or answer: the decisive `path:line` evidence.

Cite the package, pinned version, and pin location when the answer rests on third-party behaviour.

**MUST NOT** put the commit SHA in the visible reply or verification anywhere in the reply (build, test, or check runs, their results, "no test run was needed"). The commit SHA goes only in the hidden block; verification goes only in the report's `verification` field. Rationale: reviewers read the change, not the agent's process.

When this run's commits make an earlier marked reply in another thread inaccurate, post a correction in that thread naming what changed.

*Load and follow the `github` skill to post replies to review threads* using Reviews, **Reply**, for one final marked answer per pending thread. Save the complete published comments array before replying and retain the returned confirmed comment. Require no GraphQL `errors`, a returned comment ID, and exact complete-body read-back before treating it as confirmed. A failed or uncertain reply leaves the thread open; refetch before retrying to avoid duplicates. A reconciliation retry needs no new reply solely to resolve an existing answer.

Apply independently per thread:

| Origin and outcome | Action |
|---|---|
| Agent; fix pushed and verified | Reply, then resolve. |
| Agent; evidence shows concern satisfied or incorrect | Explain briefly, then resolve. |
| Agent; clarification or preference needed | Ask one focused question; leave open. |
| Agent; human clarification arrives | Reassess, fix or answer; resolve only once settled. |
| Agent; deferral proposed | Ask whether to track separately; leave open. |
| Agent; deferral confirmed, no existing work item supplied | Acknowledge only; leave open and report follow-up agreed, work item not created. |
| Agent; deferral explicitly accepted and existing work item supplied | Reference the supplied destination; resolve after the usual checks. |
| Agent; failed verification, push, reply, or unresolved evidence | Report blocker; leave open for a safe rerun. |
| Any; product-owner confirmation required | Thank the reviewer and say it will be confirmed with the PO; leave open; report as a human action. |
| Any; reviewer asks the agent to create a work item | Reply that a human will create it; leave open; report a human action with a drafted title and body. |
| Human/unknown; any outcome | Fix or answer; manual closure only. |

**MUST NOT** create a follow-up issue or work item, even after confirmation or if automatic creation seems faster/simpler. Rationale: this flow records agreement only; work item creation is reserved for a future workflow. After confirmation, take no work item action or deferred implementation action. On rerun, wait without repeating the request while no existing work item is supplied. An accepted but untracked deferral is not settled and must not resolve.

**MUST NOT** infer origin from login or auto-resolve human/unknown threads, even if same-author checks are simpler. Rationale: humans and agents share credentials. Code Review produces findings; Address handles replies and closure, without an agent debate loop.

Before each resolution, *Load and follow the `github` skill to manage review threads and pull requests* using Reviews, **Resolve**, with the recorded published comments array: refetch context/head, compare the verified snapshot, mutate, and confirm read-back. Changed comments/head require reassessment; errors leave closure unconfirmed. Report, then refetch on rerun without a duplicate reply.

Done when each actionable thread has a confirmed answer and independent closure decision, or an explicit waiting/blocker reason; only settled agent threads are resolved.

## 9. Cleanup

If setup created a worktree, leave `WORKTREE_PATH` and verify the remote PR head equals the verified local HEAD. *Load and follow the `git` skill to run verified worktree lifecycle and removal using Worktrees* with the saved record and verified HEAD. After verified removal, delete the local branch through *Load and follow the `git` skill to run verified branch naming and lifecycle* using Branches with the verified published head. Preserve and report blocked cleanup and any remaining path or branch.

Done when `WORKTREE_PATH` no longer exists and the local `$headRef` branch is gone; the remote branch and the PR are untouched.

## 10. Report

| Section | Contents |
|---|---|
| Gate | The `counts` from §0 and the `action` that let the run continue. |
| Issues | One row per `issue`: `issueId`, class, verdict, commit sha or `none`, threads replied and resolved. |
| Open threads | Questions/blockers awaiting clarification or evidence; agreed deferrals awaiting a supplied work item (follow-up agreed, work item not created); answered human/unknown threads awaiting manual closure. |
| Human actions | Product-owner confirmations needed; requested work items with drafted title and body; code scanning alerts needing dismissal. |
| Skipped threads | Threads reported without a reply and why. |
| Verification | `$buildCommand` and `$testCommand`, or the note that they are absent and which issues went unverified. |
| Residual findings | Anything the investigation turned up that no reviewer asked about. Reported, not fixed. |

## Rules

- Push to `$headRef` through *Load and follow the `git` skill to run verified branch naming and lifecycle* using Branches with the originally observed remote SHA. `--force`, `--force-with-lease`, `--amend`, and rebasing a pushed commit stay off the table — the reviewer is reading these commits as you write them.
- One `issue`, one commit. One run, one push.
- Apply the decision rule in Investigate every substantive issue before asking the reviewer; escalate blocking uncertainty, not routine remedy selection.
- Reply to new work; reconcile unresolved agent threads without duplicate replies. An unanswered question remains open until clarification; a posted answer alone is not completion.
