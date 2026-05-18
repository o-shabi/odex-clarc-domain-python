from oclarcdo.constants.exception_type import ExceptionType
from oclarcdo.exceptions.domain import DomainException


class PolicyViolationException(DomainException):
    """Raised when a guard policy or invariant is violated."""

    def __init__(self, rule: str, details: str) -> None:
        super().__init__(
            f"The policy '{rule}' has been violated: {details}",
            ExceptionType.POLICY_VIOLATION,
        )
        self.rule = rule
        self.details = details
