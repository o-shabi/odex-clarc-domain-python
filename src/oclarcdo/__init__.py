"""CLARC domain-layer primitives: aggregates, events, specifications, policies, repositories."""

from oclarcdo import (
    aggregates,
    constants,
    contexts,
    dtos,
    events,
    exceptions,
    policies,
    repositories,
    services,
    specifications,
    value_objects,
)
from oclarcdo.aggregates import BaseAggregate, StatefulAggregate
from oclarcdo.constants import ExceptionType
from oclarcdo.contexts import TransactionContextProtocol
from oclarcdo.dtos import BaseData
from oclarcdo.events import AggregateEvent, AggregateEventProtocol
from oclarcdo.exceptions import (
    ConcurrencyException,
    DomainException,
    EntityNotFoundException,
    InvalidEntityStateException,
    PolicyViolationException,
)
from oclarcdo.policies import BasePolicy, PolicyProtocol
from oclarcdo.repositories import (
    AggregateRepositoryProtocol,
    BaseRepositoryProtocol,
    QueryEnhancer,
)
from oclarcdo.services import AggregateService, BaseService
from oclarcdo.specifications import (
    AndSpecification,
    NotSpecification,
    OrSpecification,
    Specification,
)
from oclarcdo.value_objects import (
    BaseRequest,
    BaseResponse,
    BaseValueObject,
    PagedRequest,
    PagedResponse,
)

__version__ = "0.2.0"

__all__ = [
    "AggregateEvent",
    "AggregateEventProtocol",
    "AggregateRepositoryProtocol",
    "AggregateService",
    "AndSpecification",
    "BaseAggregate",
    "BaseData",
    "BasePolicy",
    "BaseRepositoryProtocol",
    "BaseRequest",
    "BaseResponse",
    "BaseService",
    "BaseValueObject",
    "ConcurrencyException",
    "DomainException",
    "EntityNotFoundException",
    "ExceptionType",
    "InvalidEntityStateException",
    "NotSpecification",
    "OrSpecification",
    "PagedRequest",
    "PagedResponse",
    "PolicyProtocol",
    "PolicyViolationException",
    "QueryEnhancer",
    "Specification",
    "StatefulAggregate",
    "TransactionContextProtocol",
    "__version__",
    "aggregates",
    "constants",
    "contexts",
    "dtos",
    "events",
    "exceptions",
    "policies",
    "repositories",
    "services",
    "specifications",
    "value_objects",
]
