from dataclasses import dataclass

from oclarcdo.value_objects.base import BaseValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class BaseResponse(BaseValueObject):
    """Marker for response-shaped value objects."""
