from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantHillsy(str, Enum):
    """The type of the parent table."""

    TABLE = "TABLE"
    INTERMEDIATE_TABLE = "INTERMEDIATE_TABLE"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeVariantHillsyOrStr: TypeAlias = Annotated[TypeVariantHillsy | str, open_enum_validator(TypeVariantHillsy)]
