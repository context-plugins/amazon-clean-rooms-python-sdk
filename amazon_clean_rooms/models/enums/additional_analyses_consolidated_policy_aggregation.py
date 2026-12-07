from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalysesConsolidatedPolicyAggregation(str, Enum):
    """Additional analyses for the consolidated policy aggregation."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesConsolidatedPolicyAggregationOrStr: TypeAlias = Annotated[
    AdditionalAnalysesConsolidatedPolicyAggregation | str,
    open_enum_validator(AdditionalAnalysesConsolidatedPolicyAggregation),
]
