from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSchema(str, Enum):
    """The type of schema."""

    TABLE = "TABLE"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"
    INTERMEDIATE_TABLE = "INTERMEDIATE_TABLE"

    __str__ = str.__str__


TypeSchemaOrStr: TypeAlias = Annotated[TypeSchema | str, open_enum_validator(TypeSchema)]
