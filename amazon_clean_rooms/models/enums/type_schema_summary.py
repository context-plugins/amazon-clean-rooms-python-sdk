from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSchemaSummary(str, Enum):
    """The type of schema object."""

    TABLE = "TABLE"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"
    INTERMEDIATE_TABLE = "INTERMEDIATE_TABLE"

    __str__ = str.__str__


TypeSchemaSummaryOrStr: TypeAlias = Annotated[TypeSchemaSummary | str, open_enum_validator(TypeSchemaSummary)]
