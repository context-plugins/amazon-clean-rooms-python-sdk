from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBatchGetSchemaAnalysisRuleError(str, Enum):
    """The analysis rule type."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeBatchGetSchemaAnalysisRuleErrorOrStr: TypeAlias = Annotated[
    TypeBatchGetSchemaAnalysisRuleError | str, open_enum_validator(TypeBatchGetSchemaAnalysisRuleError)
]
