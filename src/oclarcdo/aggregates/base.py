from datetime import UTC, datetime
from uuid import UUID

from oclarcdo.events.protocols import AggregateEventProtocol


class BaseAggregate[TId]:
    """Aggregate root with identity, audit fields, and in-memory domain events."""

    def __init__(self) -> None:
        self.id: TId = None  # type: ignore[assignment]
        self.created_at: datetime = datetime.now(UTC)
        self.last_modified_at: datetime | None = None
        self._events: list[AggregateEventProtocol] = []

    def mark_modified(self) -> None:
        """Set ``last_modified_at`` to the current UTC time."""
        self.last_modified_at = datetime.now(UTC)

    def _add_event(self, aggregate_event: AggregateEventProtocol) -> None:
        self._events.append(aggregate_event)

    def clear_events(self) -> None:
        """Remove all pending domain events (typically after dispatch)."""
        self._events.clear()

    def list_events(self) -> tuple[AggregateEventProtocol, ...]:
        """Immutable view of pending domain events."""
        return tuple(self._events)

    def find_event(self, event_id: UUID) -> AggregateEventProtocol | None:
        for event in self._events:
            if event.event_id == event_id:
                return event
        return None
