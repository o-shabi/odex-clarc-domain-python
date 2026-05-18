from oclarcdo.constants import ExceptionType
from oclarcdo.exceptions import (
    ConcurrencyException,
    EntityNotFoundException,
    InvalidEntityStateException,
    PolicyViolationException,
)


def test_domain_exception_types() -> None:
    assert PolicyViolationException("Rule", "detail").type == ExceptionType.POLICY_VIOLATION
    assert EntityNotFoundException("User", 1).type == ExceptionType.ENTITY_NOT_FOUND
    assert ConcurrencyException("User", 1).type == ExceptionType.CONCURRENCY
    assert (
        InvalidEntityStateException("Order", "cancelled").type
        == ExceptionType.INVALID_ENTITY_STATE
    )
