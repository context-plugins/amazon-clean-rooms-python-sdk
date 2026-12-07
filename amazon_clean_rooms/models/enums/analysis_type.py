from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisType(str, Enum):
    """The type of analysis that can be performed on the schema. A schema can have an analysisType of DIRECT_ANALYSIS,
    ADDITIONAL_ANALYSIS_FOR_AUDIENCE_GENERATION, or both."""

    DIRECT_ANALYSIS = "DIRECT_ANALYSIS"
    ADDITIONAL_ANALYSIS = "ADDITIONAL_ANALYSIS"

    __str__ = str.__str__


AnalysisTypeOrStr: TypeAlias = Annotated[AnalysisType | str, open_enum_validator(AnalysisType)]
