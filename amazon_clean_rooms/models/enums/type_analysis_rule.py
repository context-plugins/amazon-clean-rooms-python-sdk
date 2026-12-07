from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAnalysisRule(str, Enum):
    """The type of analysis rule."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeAnalysisRuleOrStr: TypeAlias = Annotated[TypeAnalysisRule | str, open_enum_validator(TypeAnalysisRule)]
