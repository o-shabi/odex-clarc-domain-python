from oclarcdo.specifications.base import Predicate, Specification


class NotSpecification[T](Specification[T]):
    def __init__(self, inner: Specification[T]) -> None:
        self._inner = inner

    def to_predicate(self) -> Predicate[T]:
        inner_fn = self._inner.to_predicate()
        return lambda entity: not inner_fn(entity)
