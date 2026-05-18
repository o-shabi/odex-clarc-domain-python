from oclarcdo.repositories.base import BaseRepositoryProtocol


class BaseService:
    """Service that depends on a unit-of-work repository boundary."""

    def __init__(self, repository: BaseRepositoryProtocol) -> None:
        self._repository = repository

    @property
    def repository(self) -> BaseRepositoryProtocol:
        return self._repository
