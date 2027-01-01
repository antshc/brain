# Python code style

Follow neighboring conventions for unspecified style.

## Typing & imports

- MUST start every module with `from __future__ import annotations`.
- MUST use PEP 604/585 hints (`str | None`, `list[str]`, `dict[str, int]`); MUST NOT use `typing.Optional`/`List`/`Dict`.
- SHOULD keep imports at module scope unless the file already uses lazy in-function imports for an expensive/optional dependency.

## Type safety

- MUST annotate function and method parameters (except `self`/`cls`), return types and instance/class state. Use local inference when types remain precise.
- MUST parameterize collections and generics; use `TypeVar` or type parameters to preserve input/output type relationships.
- MUST use `TypedDict` or typed models for fixed record shapes, `Protocol` or typed abstract classes for behavioral contracts, and `Callable` with explicit parameter and return types for callbacks.
- MUST narrow unions and `None` before use; use `assert_never` for exhaustive variant handling.
- MUST treat untyped external values as `object` until validated and narrowed; return typed values from parsers.
- MUST NOT introduce or propagate `Any`, unchecked casts or dynamic attribute access that bypasses type checking.
- MUST mark overrides with `@override` from `typing` or available `typing_extensions`.
- MUST NOT silence type errors with ignore directives, weakened checks or unjustified type widening.

## Naming & structure

- MUST use `snake_case` for functions/variables, `PascalCase` for classes.
- MUST use `snake_case` attributes on serialized models; map wire names with explicit aliases (`pr_url: str = Field(alias="prUrl")`) and serialize with `model_dump(by_alias=True)`. Ruff `N815` enforces attribute casing.
- SHOULD use Pydantic v2 for validated API/JSON boundaries; use a lightweight explicit serializer for simple dataclasses without validation.
- MUST use `@dataclass(frozen=True)` for simple immutable value objects.
- Prefer functions over stateless service classes.
- MUST use f-strings for interpolation.
- MUST NOT use mutable default arguments or share state across invocations.
- SHOULD prefer `pathlib.Path` over `os.path`.
- SHOULD accept typed injectable dependencies (`now`, `sleep`, a client) as keyword-only parameters; use explicit defaults when optional.

## Exceptions — the #1 recurring bug class

- MUST verify the actual exception type a call raises (library source/docs) before writing `except`; never assume the "obviously named" class is the one thrown.
- MUST name caught exception variables `exception`.
- MUST NOT use bare `except:` or blanket `except Exception:` for control-flow/retry logic.

## Output & logging

- MUST print user-facing errors to `sys.stderr`.
- SHOULD reuse the module's existing `logging` pattern for diagnostic detail when one already exists.

## Tests

- MUST NOT add boolean parameters to test functions, parametrized cases or test helpers when an enum, a domain value, a collection or a separately named helper can express the case. Allowed: the boolean is the input of the contract under test.

## Scope discipline

- MUST NOT add docstrings/comments that restate the next line.
- MUST NOT refactor, rename, or reformat code outside the lines a task requires changing.
- MUST NOT add a new dependency unless the task needs it and it is already used elsewhere in the codebase.
- MUST keep changes inside the affected package.
- MUST update affected behavior tests and runnable entry points.
