from __future__ import annotations

import json
from collections.abc import Callable, Sequence
from typing import TypeGuard, TypeVar

JsonObject = dict[str, object]
_T = TypeVar("_T")
decode_json: Callable[[str], object] = json.loads


def _is_dict(value: object) -> TypeGuard[dict[object, object]]:
    return isinstance(value, dict)


def is_object(value: object) -> TypeGuard[JsonObject]:
    return _is_dict(value) and all(isinstance(key, str) for key in value)


def is_array(value: object) -> TypeGuard[Sequence[object]]:
    return isinstance(value, list)


def require_object(value: object, field: str) -> JsonObject:
    if not is_object(value):
        raise ValueError(f"{field} must be a JSON object")
    return value


def require_array(value: object, field: str) -> Sequence[object]:
    if not is_array(value):
        raise ValueError(f"{field} must be a JSON array")
    return value


def require_objects(value: object, field: str) -> list[JsonObject]:
    return [
        require_object(item, f"{field}[{index}]")
        for index, item in enumerate(require_array(value, field))
    ]


def require_type(value: object, expected: type[_T], field: str) -> _T:
    if not isinstance(value, expected) or (expected is int and isinstance(value, bool)):
        raise ValueError(f"{field} must be {expected.__name__}")
    return value


def optional_type(value: object, expected: type[_T], field: str) -> _T | None:
    return None if value is None else require_type(value, expected, field)


def object_at(value: JsonObject, *fields: str) -> JsonObject:
    for field in fields:
        value = require_object(value[field], field)
    return value
