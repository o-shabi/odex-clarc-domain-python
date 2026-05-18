from oclarcdo.constants.exception_type import ExceptionType
from oclarcdo.exceptions.domain import DomainException


class InvalidEntityStateException(DomainException):
    """Raised when an operation is invalid for the entity's current state."""

    def __init__(self, entity_name: str, state: str) -> None:
        super().__init__(
            f"{entity_name} is in invalid state: {state}",
            ExceptionType.INVALID_ENTITY_STATE,
        )
        self.entity_name = entity_name
        self.state = state
