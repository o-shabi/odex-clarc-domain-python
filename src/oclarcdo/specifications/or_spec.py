from oclarcdo.specifications.base import Predicate, Specification


class OrSpecification[T](Specification[T]):
    def __init__(self, left: Specification[T], right: Specification[T]) -> None:
        self._left = left
        self._right = right

    def to_predicate(self) -> Predicate[T]:
        left_fn = self._left.to_predicate()
        right_fn = self._right.to_predicate()
        return lambda entity: left_fn(entity) or right_fn(entity)
