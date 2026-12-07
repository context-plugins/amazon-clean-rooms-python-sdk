from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSchemaAnalysisRuleRequest(str, Enum):
    """The type of analysis rule schema that you are requesting."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeSchemaAnalysisRuleRequestOrStr: TypeAlias = Annotated[
    TypeSchemaAnalysisRuleRequest | str, open_enum_validator(TypeSchemaAnalysisRuleRequest)
]
