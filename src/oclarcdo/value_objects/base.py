from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class BaseValueObject:
    """Marker for domain or application value objects."""
