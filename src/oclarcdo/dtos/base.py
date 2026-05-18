from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class BaseData:
    """Marker for cross-cutting data transfer shapes between layers."""
