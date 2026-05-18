from dataclasses import dataclass

from oclarcdo.value_objects.responses.base import BaseResponse


@dataclass(frozen=True, slots=True, kw_only=True)
class PagedResponse[T](BaseResponse):
    """Paged payload: a window of items plus the total count across all pages."""

    data: list[T]
    total: int
