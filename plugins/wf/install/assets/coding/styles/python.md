# Python code style

Follow neighboring conventions for unspecified style; repository overrides win. Existing untyped code does not justify new unsafe typing.

## Typing & imports

- MUST start every module with `from __future__ import annotations`.
- MUST use PEP 604/585 hints (`str | None`, `list[str]`, `dict[str, int]`); MUST NOT use `typing.Optional`/`List`/`Dict`.
- SHOULD keep imports at module scope unless the file already uses lazy in-function imports for an expensive/optional dependency.

## Type safety

- Type parameters, returns and domain state.
- Use `NewType` for distinct semantic primitives; validated value objects when runtime invariants matter.
- Use `TypedDict` for structured dictionaries and `Protocol` for behavioral contracts.
- Model variants with tagged unions and exhaustive handling.
- Parse external data into typed models at boundaries; derive types from authoritative schemas where supported.
- Avoid `Any`, unchecked casts and diagnostic suppression.

## Object-oriented design

- Encapsulate invariants and state transitions.
- Prefer composition over inheritance.
- Keep behavior with the domain data it governs.
- Prefer functions over stateless service classes.
- Separate domain, transport and persistence models when responsibilities differ.

## Naming & structure

- MUST use `snake_case` for functions/variables, `PascalCase` for classes.
- MUST use `@dataclass(frozen=True)` for simple immutable value objects.
- MUST use f-strings for interpolation.
- MUST NOT use mutable default arguments or share state across invocations.
- SHOULD prefer `pathlib.Path` over `os.path`.
- SHOULD accept injectable dependencies (`now`, `sleep`, a client) as optional keyword-only params for testability.

## Exceptions — the #1 recurring bug class

- MUST verify the actual exception type a call raises (library source/docs) before writing `except`; never assume the "obviously named" class is the one thrown.
- MUST name caught exception variables `exception`.
- MUST NOT use bare `except:` or blanket `except Exception:` for control-flow/retry logic.

## Output & logging

- MUST print user-facing errors to `sys.stderr`.
- SHOULD reuse the module's existing `logging` pattern for diagnostic detail when one already exists.

## Verification

- Run repository-configured quality gates for affected code.
- Fix new violations without weakening rules or suppressing diagnostics.

## Scope discipline

- MUST NOT add docstrings/comments that restate the next line.
- MUST NOT refactor, rename, or reformat code outside the lines a task requires changing.
- MUST NOT add a new dependency unless the task needs it and it is already used elsewhere in the codebase.
- MUST keep changes inside the affected package.
- MUST update affected behavior tests and runnable entry points.
