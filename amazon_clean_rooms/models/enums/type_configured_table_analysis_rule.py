from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeConfiguredTableAnalysisRule(str, Enum):
    """The type of configured table analysis rule."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeConfiguredTableAnalysisRuleOrStr: TypeAlias = Annotated[
    TypeConfiguredTableAnalysisRule | str, open_enum_validator(TypeConfiguredTableAnalysisRule)
]
