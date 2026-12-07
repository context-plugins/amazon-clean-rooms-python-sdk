from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetSchemaAnalysisRule(str, Enum):
    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeGetSchemaAnalysisRuleOrStr: TypeAlias = Annotated[
    TypeGetSchemaAnalysisRule | str, open_enum_validator(TypeGetSchemaAnalysisRule)
]
