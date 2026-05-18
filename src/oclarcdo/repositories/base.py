from collections.abc import Awaitable, Callable
from typing import Protocol, TypeVar

from oclarcdo.contexts.transaction import TransactionContextProtocol

TResponse = TypeVar("TResponse")


class BaseRepositoryProtocol(Protocol):
    """Persistence unit-of-work: save changes and transactional execution."""

    async def save_changes_async(self) -> bool:
        """Persist pending changes; return value semantics are implementation-defined."""
        ...

    async def execute_in_transaction_async(
        self,
        operation: Callable[[], Awaitable[TResponse]],
    ) -> TResponse:
        ...

    async def execute_in_transaction_with_context_async(
        self,
        operation: Callable[[TransactionContextProtocol], Awaitable[TResponse]],
    ) -> TResponse:
        ...
