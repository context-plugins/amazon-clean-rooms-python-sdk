from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisRuleType(str, Enum):
    """The type of analysis rule."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


AnalysisRuleTypeOrStr: TypeAlias = Annotated[AnalysisRuleType | str, open_enum_validator(AnalysisRuleType)]
