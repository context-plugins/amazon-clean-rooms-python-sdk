from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDifferentialPrivacyPreviewAggregation(str, Enum):
    """The type of aggregation function."""

    AVG = "AVG"
    COUNT = "COUNT"
    COUNT_DISTINCT = "COUNT_DISTINCT"
    SUM = "SUM"
    STDDEV = "STDDEV"

    __str__ = str.__str__


TypeDifferentialPrivacyPreviewAggregationOrStr: TypeAlias = Annotated[
    TypeDifferentialPrivacyPreviewAggregation | str, open_enum_validator(TypeDifferentialPrivacyPreviewAggregation)
]
