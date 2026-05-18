from datetime import UTC, datetime
from uuid import UUID

from oclarcdo.events import AggregateEvent


def test_aggregate_event_defaults() -> None:
    event = AggregateEvent()
    assert isinstance(event.event_id, UUID)
    assert event.occurred_on.tzinfo == UTC

    event_id = UUID("00000000-0000-4000-8000-000000000001")
    custom = AggregateEvent(
        event_id=event_id,
        occurred_on=datetime(2020, 1, 1, tzinfo=UTC),
    )
    assert custom.event_id == event_id
