from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDifferentialPrivacyPrivacyBudgetAggregation(str, Enum):
    """The different types of aggregation functions that you can perform."""

    AVG = "AVG"
    COUNT = "COUNT"
    COUNT_DISTINCT = "COUNT_DISTINCT"
    SUM = "SUM"
    STDDEV = "STDDEV"

    __str__ = str.__str__


TypeDifferentialPrivacyPrivacyBudgetAggregationOrStr: TypeAlias = Annotated[
    TypeDifferentialPrivacyPrivacyBudgetAggregation | str,
    open_enum_validator(TypeDifferentialPrivacyPrivacyBudgetAggregation),
]
