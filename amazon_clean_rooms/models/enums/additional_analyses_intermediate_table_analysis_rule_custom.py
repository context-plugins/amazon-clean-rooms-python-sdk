from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalysesIntermediateTableAnalysisRuleCustom(str, Enum):
    """The setting that controls whether additional analyses are allowed on the intermediate table."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesIntermediateTableAnalysisRuleCustomOrStr: TypeAlias = Annotated[
    AdditionalAnalysesIntermediateTableAnalysisRuleCustom | str,
    open_enum_validator(AdditionalAnalysesIntermediateTableAnalysisRuleCustom),
]
