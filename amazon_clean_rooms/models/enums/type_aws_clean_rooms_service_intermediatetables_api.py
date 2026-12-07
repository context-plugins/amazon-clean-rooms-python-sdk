from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCleanRoomsServiceIntermediatetablesApi(str, Enum):
    """The type of the dependency table."""

    TABLE = "TABLE"
    INTERMEDIATE_TABLE = "INTERMEDIATE_TABLE"
    ID_MAPPING_TABLE = "ID_MAPPING_TABLE"

    __str__ = str.__str__


TypeAwsCleanRoomsServiceIntermediatetablesApiOrStr: TypeAlias = Annotated[
    TypeAwsCleanRoomsServiceIntermediatetablesApi | str,
    open_enum_validator(TypeAwsCleanRoomsServiceIntermediatetablesApi),
]
