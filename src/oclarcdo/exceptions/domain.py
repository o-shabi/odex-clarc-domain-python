from oclarcdo.constants.exception_type import ExceptionType


class DomainException(Exception):
    """Base class for domain failures that should not be swallowed generically."""

    def __init__(self, message: str, exception_type: ExceptionType) -> None:
        super().__init__(message)
        self.type = exception_type
