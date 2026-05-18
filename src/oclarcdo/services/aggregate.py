from collections.abc import Awaitable, Callable
from typing import TypeVar

from oclarcdo.repositories.base import BaseRepositoryProtocol
from oclarcdo.services.base import BaseService

TResponse = TypeVar("TResponse")


class AggregateService(BaseService):
    """Forwards transaction and save operations to the underlying repository."""

    def __init__(self, repository: BaseRepositoryProtocol) -> None:
        super().__init__(repository)

    async def execute_in_repository_transaction_async(
        self,
        operation: Callable[[], Awaitable[TResponse]],
    ) -> TResponse:
        return await self.repository.execute_in_transaction_async(operation)

    async def save_repository_changes_async(self) -> bool:
        return await self.repository.save_changes_async()
