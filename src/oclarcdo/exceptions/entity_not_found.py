from oclarcdo.constants.exception_type import ExceptionType
from oclarcdo.exceptions.domain import DomainException


class EntityNotFoundException(DomainException):
    """Raised when a lookup by key did not return an entity."""

    def __init__(self, entity_name: str, entity_id: object) -> None:
        super().__init__(
            f"{entity_name} with ID {entity_id} was not found",
            ExceptionType.ENTITY_NOT_FOUND,
        )
        self.entity_name = entity_name
        self.entity_id = entity_id
