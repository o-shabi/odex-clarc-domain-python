from collections.abc import Callable, Iterable, Sequence
from typing import Protocol

from oclarcdo.repositories.base import BaseRepositoryProtocol
from oclarcdo.repositories.types import QueryEnhancer

type Predicate[TEntity] = Callable[[TEntity], bool]


class AggregateRepositoryProtocol[TEntity, TId](BaseRepositoryProtocol, Protocol):
    """Repository for a single aggregate root keyed by ``TId``."""

    async def find_by_id_async(
        self,
        entity_id: TId,
        *,
        include_builder: QueryEnhancer | None = None,
    ) -> TEntity | None: ...

    async def find_by_ids_async(
        self,
        ids: Sequence[TId],
        *,
        include_builder: QueryEnhancer | None = None,
    ) -> tuple[TEntity, ...]: ...

    async def first_or_default_async(
        self,
        predicate: Predicate[TEntity],
        *,
        include_builder: QueryEnhancer | None = None,
    ) -> TEntity | None: ...

    async def exists_async(self, predicate: Predicate[TEntity]) -> bool: ...

    async def count_async(self, predicate: Predicate[TEntity]) -> int: ...

    async def list_all_async(self) -> list[TEntity]: ...

    async def list_async(
        self,
        predicate: Predicate[TEntity],
        *,
        include_builder: QueryEnhancer | None = None,
    ) -> list[TEntity]: ...

    async def add_async(self, entity: TEntity) -> TEntity: ...

    async def add_range_async(self, entities: Iterable[TEntity]) -> None: ...

    def update(self, entity: TEntity) -> None: ...

    def update_range(self, entities: Iterable[TEntity]) -> None: ...

    async def update_async(self, entity: TEntity) -> None: ...

    def delete(self, entity: TEntity) -> None: ...

    def delete_range(self, entities: Iterable[TEntity]) -> None: ...

    async def delete_by_id_async(self, entity_id: TId) -> None: ...

    async def delete_async(self, predicate: Predicate[TEntity]) -> None: ...

    def attach(self, entity: TEntity) -> None: ...

    def attach_range(self, entities: Iterable[TEntity]) -> None: ...

    def mark_as_unchanged(self, entity: TEntity) -> None: ...
