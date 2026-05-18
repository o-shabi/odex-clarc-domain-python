import pytest

from oclarcdo.exceptions import PolicyViolationException
from oclarcdo.policies import BasePolicy


class TestBasePolicy:
    def test_require_null_or_empty_accepts_none(self) -> None:
        BasePolicy[str]().require_null_or_empty(None)

    def test_require_null_or_empty_accepts_empty_string(self) -> None:
        BasePolicy[str]().require_null_or_empty("")

    def test_require_null_or_empty_throws_when_string_has_content(self) -> None:
        with pytest.raises(PolicyViolationException) as exc_info:
            BasePolicy[str]().require_null_or_empty("a")
        assert "must be null or empty" in str(exc_info.value).lower()

    def test_require_not_null_throws_with_stable_message_when_none(self) -> None:
        with pytest.raises(PolicyViolationException) as exc_info:
            BasePolicy[str]().require_not_null(None)
        assert "cannot be null" in str(exc_info.value).lower()

    def test_require_not_null_nor_empty_accepts_non_empty_string(self) -> None:
        BasePolicy[str]().require_not_null_nor_empty("ok")

    def test_require_not_null_nor_empty_throws_for_empty_string(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[str]().require_not_null_nor_empty("")

    def test_require_not_null_nor_empty_typed_accepts_reference_when_non_empty(self) -> None:
        BasePolicy[int]().require_not_null_nor_empty_typed("x")

    def test_require_not_null_nor_empty_typed_throws_when_none(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[int]().require_not_null_nor_empty_typed(None)

    def test_require_null_throws_when_not_none(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[str]().require_null("value")

    def test_require_true_and_false(self) -> None:
        policy = BasePolicy[str]()
        policy.require_true(True)
        policy.require_false(False)
        with pytest.raises(PolicyViolationException):
            policy.require_true(False)
        with pytest.raises(PolicyViolationException):
            policy.require_false(True)

    def test_require_not_null_nor_empty_rejects_empty_uuid(self) -> None:
        from uuid import UUID

        with pytest.raises(PolicyViolationException):
            BasePolicy[UUID]().require_not_null_nor_empty(UUID(int=0))

    def test_require_not_null_nor_empty_rejects_empty_list(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[list[str]]().require_not_null_nor_empty([])

    def test_require_not_null_nor_empty_rejects_empty_bytes(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[bytes]().require_not_null_nor_empty(b"")

    def test_require_not_null_nor_empty_rejects_empty_mapping(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[dict[str, str]]().require_not_null_nor_empty({})

    def test_require_not_null_nor_empty_rejects_empty_iterator(self) -> None:
        with pytest.raises(PolicyViolationException):
            BasePolicy[object]().require_not_null_nor_empty(iter(()))
