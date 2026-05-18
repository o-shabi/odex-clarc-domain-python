from datetime import UTC, datetime

from oclarcdo.aggregates.base import BaseAggregate


class StatefulAggregate[TId](BaseAggregate[TId]):
    """Aggregate with active/inactive and soft-delete lifecycle flags."""

    def __init__(self) -> None:
        super().__init__()
        self.is_active: bool = True
        self.activated_at: datetime | None = None
        self.deactivated_at: datetime | None = None
        self.is_soft_deleted: bool = False
        self.soft_deleted_at: datetime | None = None
        self.restored_at: datetime | None = None

    def soft_delete(self) -> None:
        self.is_soft_deleted = True
        self.soft_deleted_at = datetime.now(UTC)

    def restore(self) -> None:
        self.is_soft_deleted = False
        self.restored_at = datetime.now(UTC)

    def activate(self) -> None:
        self.is_active = True
        self.activated_at = datetime.now(UTC)

    def deactivate(self) -> None:
        self.is_active = False
        self.deactivated_at = datetime.now(UTC)
