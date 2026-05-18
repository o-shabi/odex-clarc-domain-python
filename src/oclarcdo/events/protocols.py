from datetime import datetime
from typing import Protocol
from uuid import UUID


class AggregateEventProtocol(Protocol):
    """Domain event raised by an aggregate; dispatch belongs in infrastructure."""

    @property
    def event_id(self) -> UUID: ...

    @property
    def occurred_on(self) -> datetime: ...
