from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeConfiguredTableAssociationAnalysisRule(str, Enum):
    """The type of the configured table association analysis rule."""

    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeConfiguredTableAssociationAnalysisRuleOrStr: TypeAlias = Annotated[
    TypeConfiguredTableAssociationAnalysisRule | str, open_enum_validator(TypeConfiguredTableAssociationAnalysisRule)
]
