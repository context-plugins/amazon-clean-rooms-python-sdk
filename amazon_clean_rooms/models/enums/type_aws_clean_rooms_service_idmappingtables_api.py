from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCleanRoomsServiceIdmappingtablesApi(str, Enum):
    """The type of the input source of the ID mapping table."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


TypeAwsCleanRoomsServiceIdmappingtablesApiOrStr: TypeAlias = Annotated[
    TypeAwsCleanRoomsServiceIdmappingtablesApi | str, open_enum_validator(TypeAwsCleanRoomsServiceIdmappingtablesApi)
]
