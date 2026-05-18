from dataclasses import dataclass

from oclarcdo.value_objects.requests.base import BaseRequest

_MIN_PAGE = 1
_MIN_PAGE_SIZE = 1
_MAX_PAGE_SIZE = 512
_DEFAULT_PAGE_SIZE = 20


@dataclass(frozen=True, slots=True, kw_only=True)
class PagedRequest(BaseRequest):
    """Pagination and sorting inputs for list endpoints."""

    page: int = _MIN_PAGE
    page_size: int = _DEFAULT_PAGE_SIZE
    sort_by: str | None = None
    sort_descending: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(self, "page", max(_MIN_PAGE, self.page))
        object.__setattr__(
            self,
            "page_size",
            max(_MIN_PAGE_SIZE, min(_MAX_PAGE_SIZE, self.page_size)),
        )

    @property
    def skip_count(self) -> int:
        return (self.page - 1) * self.page_size
