from oclarcdo.constants.exception_type import ExceptionType
from oclarcdo.exceptions.domain import DomainException


class ConcurrencyException(DomainException):
    """Raised when persistence detects an optimistic concurrency conflict."""

    def __init__(self, entity_name: str, entity_id: object) -> None:
        super().__init__(
            f"{entity_name} with ID '{entity_id}' was modified by another process",
            ExceptionType.CONCURRENCY,
        )
        self.entity_name = entity_name
        self.entity_id = entity_id
