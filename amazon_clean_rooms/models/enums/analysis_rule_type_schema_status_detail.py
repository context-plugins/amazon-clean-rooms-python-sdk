from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisRuleTypeSchemaStatusDetail(str, Enum):
    """The analysis rule type for which the schema status has been evaluated."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


AnalysisRuleTypeSchemaStatusDetailOrStr: TypeAlias = Annotated[
    AnalysisRuleTypeSchemaStatusDetail | str, open_enum_validator(AnalysisRuleTypeSchemaStatusDetail)
]
