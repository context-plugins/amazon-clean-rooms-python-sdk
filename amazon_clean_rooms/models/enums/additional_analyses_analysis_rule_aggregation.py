from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalysesAnalysisRuleAggregation(str, Enum):
    """An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the
    direct query. The additionalAnalyses parameter is currently supported for the list analysis rule (AnalysisRuleList)
    and the custom analysis rule (AnalysisRuleCustom)."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesAnalysisRuleAggregationOrStr: TypeAlias = Annotated[
    AdditionalAnalysesAnalysisRuleAggregation | str, open_enum_validator(AdditionalAnalysesAnalysisRuleAggregation)
]
