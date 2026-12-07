from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisRuleTypeWithoutAggregation(str, Enum):
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


AnalysisRuleTypeWithoutAggregationOrStr: TypeAlias = Annotated[
    AnalysisRuleTypeWithoutAggregation | str, open_enum_validator(AnalysisRuleTypeWithoutAggregation)
]
