from oclarcdo.specifications import Specification
from oclarcdo.specifications.base import Predicate


class IsActiveSpec(Specification[dict[str, object]]):
    def to_predicate(self) -> Predicate[dict[str, object]]:
        return lambda entity: bool(entity.get("is_active"))


class NameContainsSpec(Specification[dict[str, object]]):
    def __init__(self, fragment: str) -> None:
        self._fragment = fragment

    def to_predicate(self) -> Predicate[dict[str, object]]:
        return lambda entity: self._fragment in str(entity.get("name", ""))


def test_specification_composition() -> None:
    user = {"is_active": True, "name": "alex"}
    inactive = {"is_active": False, "name": "alex"}

    spec = IsActiveSpec().and_(NameContainsSpec("al"))
    assert spec.is_satisfied_by(user) is True
    assert spec.is_satisfied_by(inactive) is False

    or_spec = IsActiveSpec().or_(NameContainsSpec("alex"))
    assert or_spec.is_satisfied_by(inactive) is True

    not_spec = IsActiveSpec().not_()
    assert not_spec.is_satisfied_by(inactive) is True
    assert not_spec.to_func()(user) is False
    assert spec(user) is True
