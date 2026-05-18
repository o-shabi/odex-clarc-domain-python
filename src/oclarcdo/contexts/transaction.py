from typing import Protocol


class TransactionContextProtocol(Protocol):
    """Cooperative transaction control for unit-of-work implementations."""

    def mark_for_rollback(self, reason: str | None = None) -> None: ...

    @property
    def should_rollback(self) -> bool: ...

    @property
    def is_committed(self) -> bool: ...

    @property
    def is_rolled_back(self) -> bool: ...
