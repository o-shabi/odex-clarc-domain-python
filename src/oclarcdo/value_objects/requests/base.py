from dataclasses import dataclass

from oclarcdo.value_objects.base import BaseValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class BaseRequest(BaseValueObject):
    """Marker for request-shaped value objects (commands or query parameters)."""
