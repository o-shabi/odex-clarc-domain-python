from enum import StrEnum


class ExceptionType(StrEnum):
    """Categories domain exceptions for mapping at application boundaries."""

    UNKNOWN = "unknown"
    POLICY_VIOLATION = "policy_violation"
    CONCURRENCY = "concurrency"
    ENTITY_NOT_FOUND = "entity_not_found"
    INVALID_ENTITY_STATE = "invalid_entity_state"
