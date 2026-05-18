from datetime import UTC, datetime
from uuid import UUID, uuid4

from oclarcdo.aggregates import BaseAggregate, StatefulAggregate
from oclarcdo.events import AggregateEvent


class ProductRenamed(AggregateEvent):
    pass


class Product(StatefulAggregate[UUID]):
    def rename(self, name: str) -> None:
        self.mark_modified()
        self._add_event(ProductRenamed())


def test_base_aggregate_events() -> None:
    product = Product()
    product.id = uuid4()
    event = ProductRenamed()
    product._add_event(event)

    assert len(product.list_events()) == 1
    assert product.find_event(event.event_id) is event
    assert product.find_event(uuid4()) is None

    product.clear_events()
    assert product.list_events() == ()


def test_mark_modified_sets_timestamp() -> None:
    aggregate = BaseAggregate[int]()
    before = datetime.now(UTC)
    aggregate.mark_modified()
    assert aggregate.last_modified_at is not None
    assert aggregate.last_modified_at >= before


def test_stateful_aggregate_lifecycle() -> None:
    aggregate = StatefulAggregate[int]()
    assert aggregate.is_active is True
    assert aggregate.is_soft_deleted is False

    aggregate.deactivate()
    assert aggregate.is_active is False
    assert aggregate.deactivated_at is not None

    aggregate.activate()
    assert aggregate.is_active is True
    assert aggregate.activated_at is not None

    aggregate.soft_delete()
    assert aggregate.is_soft_deleted is True
    assert aggregate.soft_deleted_at is not None

    aggregate.restore()
    assert aggregate.is_soft_deleted is False
    assert aggregate.restored_at is not None
