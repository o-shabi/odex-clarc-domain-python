from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable

type Predicate[T] = Callable[[T], bool]


class Specification[T](ABC):
    """Composable predicate over ``T`` for in-memory checks and repository filters."""

    @abstractmethod
    def to_predicate(self) -> Predicate[T]:
        """Return a callable predicate."""

    def to_func(self) -> Predicate[T]:
        return self.to_predicate()

    def is_satisfied_by(self, entity: T) -> bool:
        return self.to_predicate()(entity)

    def and_(self, other: Specification[T]) -> Specification[T]:
        from oclarcdo.specifications.and_spec import AndSpecification

        return AndSpecification(self, other)

    def or_(self, other: Specification[T]) -> Specification[T]:
        from oclarcdo.specifications.or_spec import OrSpecification

        return OrSpecification(self, other)

    def not_(self) -> Specification[T]:
        from oclarcdo.specifications.not_spec import NotSpecification

        return NotSpecification(self)

    def __call__(self, entity: T) -> bool:
        return self.is_satisfied_by(entity)
