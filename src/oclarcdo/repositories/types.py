from collections.abc import Callable
from typing import Any, TypeVar

TEntity = TypeVar("TEntity")

# Infrastructure applies eager-loading or query customization (e.g. SQLAlchemy options).
QueryEnhancer = Callable[[Any], Any]
