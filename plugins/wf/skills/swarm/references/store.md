# Store

One store per run holds every swarm artifact. `sql` tool available → **SQL store** (session only); else **JSON store** (durable across sessions). Resume keeps the prior run's store.

| Kind | Key | JSON file in `RUN_DIR/store/` | Content |
|---|---|---|---|
| `tasks` | task ID | `tasks.json` (array) | [Task record](decompose.md#task-record); blocker edges = `blockedBy` |
| `spec` | | `spec.json` | Spec snapshot: title, body, comments |
| `graph` | | `graph.json` | Native graph read by the `github` skill (issue tasks) |
| `snapshots` | relative path | `snapshots/` | Task, comment, spec-artifact files; spec artifact index `artifacts/index.json` |
| `planner` | | `planner.json` | *Analyze the graph* envelope in [Analysis](analysis.md) |
| `effective-graph` | | `effective-graph.json` | Graph plus planner edges (issue tasks) |
| `checkpoint` | | `publication-checkpoint.json` | *Publication checkpoint* in [Publication](publication.md) |
| `evidence` | task ID | `evidence.json` (object) | Exact evidence text |
| `worktrees` | `integration` or task key | `worktrees.json` (object) | Ownership record |
| `model-outcomes` | | `model-outcomes.json` | Worker-attempt evidence |
| `handoff` | | `implementation-handoff.json` | *Implementation handoff* in [Publication](publication.md) |

## Conventions

- "Save `<kind>`" / "read `<kind>`" = the store's write / read below. Read back every write; mismatch → rewrite.
- **Write tasks:** every record `status` `pending`; read-back records, edges, `coverage` match the slicing.
- **Update a task:** `status` `pending | in_progress | done | blocked`; `done` only with *Evidence* in [Analysis](analysis.md). Record changes only through *Replanning*: rewrite whole, read back.
- **Hand to a tool:** tools take files; import every tool output before use. Remove only scratch files this run owns.
- **Resume:** tasks present → local tasks (resume); reload needed artifacts. Missing for a run whose checkpoint lists tasks → stop, report the missing store; never decompose again (slice IDs would differ from published commits).

## SQL store

- Tasks use the existing `todos` and `todo_deps`; never create them. `phase-` ids are phases; every other row is a task: `id` = slice ID, `title`, `status`, `description` = full task record. After all rows exist, one `todo_deps` row per `blockedBy` edge (`todo_id` = dependant, `depends_on` = blocker). Read tasks: non-`phase-` rows plus their edges.
- Other kinds: create once `swarm_artifacts(run TEXT NOT NULL, kind TEXT NOT NULL, key TEXT NOT NULL DEFAULT '', body TEXT NOT NULL)`, primary key `(run, kind, key)`. `run` = qualified spec ref; `body` = JSON text, or exact text for evidence.
- Write: `INSERT OR REPLACE INTO swarm_artifacts (run, kind, key, body) VALUES (?, ?, ?, ?)`. Read: `SELECT body FROM swarm_artifacts WHERE run = ? AND kind = ? AND key = ?`; omit `key` to list a kind.
- Hand to a tool: export to temp dir `SCRATCH/<kind>-<key>.json`, e.g. `graph read --out SCRATCH`; import `graph.json`, `tickets/`, `artifacts/`, checkpoint.
- Pointer: `sql:<kind>/<key>`; keyless `sql:<kind>`; tasks `sql:todos`.
- Resume: same session, by qualified spec ref. Cross-session resume needs the JSON store.

## JSON store

- `RUN_DIR` = `HARNESS_ROOT/tmp/<REPO>.runs/<spec-number | request-slug>` (unique suffix on collision; `tmp/` git-ignored). Resume takes the absolute recorded `RUN_DIR`.
- Write: complete body to a temp file in `RUN_DIR/store/`, rename over the target, parse back; never edit in place. Keyed kinds: read the whole object, set the key, write it whole.
- Hand to a tool: pass store files in place, e.g. `graph read --out RUN_DIR/store`, checkpoint run directory `RUN_DIR/store`; record or key slices → `RUN_DIR/scratch/<kind>-<key>.json`.
- Pointer: absolute path; keyed entry `<path>#<key>`.
