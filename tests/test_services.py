from collections.abc import Awaitable, Callable
from typing import TypeVar

from oclarcdo.contexts import TransactionContextProtocol
from oclarcdo.services import AggregateService

T = TypeVar("T")


class FakeRepository:
    def __init__(self) -> None:
        self.saved = False
        self.transaction_ran = False

    async def save_changes_async(self) -> bool:
        self.saved = True
        return True

    async def execute_in_transaction_async(
        self,
        operation: Callable[[], Awaitable[T]],
    ) -> T:
        self.transaction_ran = True
        return await operation()

    async def execute_in_transaction_with_context_async(
        self,
        operation: Callable[[TransactionContextProtocol], Awaitable[T]],
    ) -> T:
        raise NotImplementedError


async def test_aggregate_service_delegates() -> None:
    repo = FakeRepository()
    service = AggregateService(repo)

    assert await service.save_repository_changes_async() is True
    assert repo.saved is True

    async def work() -> str:
        return "ok"

    result = await service.execute_in_repository_transaction_async(work)
    assert result == "ok"
    assert repo.transaction_ran is True
