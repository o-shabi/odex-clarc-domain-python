from collections.abc import Collection, Iterable, Mapping
from uuid import UUID

from oclarcdo.exceptions.policy_violation import PolicyViolationException


class BasePolicy[T]:
    """Default guard policies with common empty-value rules."""

    def require_not_null(self, obj: T | None) -> None:
        if obj is None:
            raise PolicyViolationException("RequireNotNull", "The value cannot be null.")

    def require_not_null_typed(self, obj: object | None) -> None:
        if obj is None:
            raise PolicyViolationException("RequireNotNull", "The value cannot be null.")

    def require_null(self, obj: T | None) -> None:
        if obj is not None:
            raise PolicyViolationException("RequireNull", f"{obj} must be null")

    def require_not_null_nor_empty(self, obj: T | None) -> None:
        self.require_not_null(obj)
        self._check_empty(obj, "RequireNotNullNorEmpty")

    def require_not_null_nor_empty_typed(self, obj: object | None) -> None:
        self.require_not_null_typed(obj)
        self._check_empty(obj, "RequireNotNullNorEmpty")

    def require_null_or_empty(self, obj: T | None) -> None:
        if obj is None or self._is_empty(obj):
            return
        raise PolicyViolationException(
            "RequireNullOrEmpty",
            f"Object must be null or empty, but was: {obj}",
        )

    def require_true(self, value: bool) -> None:
        if not value:
            raise PolicyViolationException("RequireTrue", f"{value} must be true")

    def require_false(self, value: bool) -> None:
        if value:
            raise PolicyViolationException("RequireFalse", f"{value} must be false")

    def _check_empty(self, obj: object, policy_name: str) -> None:
        if self._is_empty(obj):
            message = self._empty_error_message(obj)
            raise PolicyViolationException(policy_name, message)

    @staticmethod
    def _is_empty(obj: object) -> bool:
        if isinstance(obj, str):
            return not obj
        if isinstance(obj, (bytes, bytearray)):
            return len(obj) == 0
        if isinstance(obj, Mapping):
            return len(obj) == 0
        if isinstance(obj, Collection) and not isinstance(obj, (str, bytes)):
            return len(obj) == 0
        if isinstance(obj, UUID):
            return obj.int == 0
        if isinstance(obj, Iterable) and not isinstance(obj, (str, bytes, Mapping)):
            return not any(True for _ in obj)
        return False

    @staticmethod
    def _empty_error_message(obj: object) -> str:
        if isinstance(obj, str):
            return "String cannot be null or empty"
        if isinstance(obj, Iterable) and not isinstance(obj, (str, bytes)):
            return "Collection cannot be null or empty"
        if isinstance(obj, UUID):
            return "Guid cannot be empty"
        return f"Object of type {type(obj).__name__} cannot be null or empty"
