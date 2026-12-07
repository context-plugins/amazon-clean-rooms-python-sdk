from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCleanRoomsServiceProtectedjobsApi(str, Enum):
    """The worker compute configuration type."""

    CR_1_X = "CR.1X"
    CR_4_X = "CR.4X"

    __str__ = str.__str__


TypeAwsCleanRoomsServiceProtectedjobsApiOrStr: TypeAlias = Annotated[
    TypeAwsCleanRoomsServiceProtectedjobsApi | str, open_enum_validator(TypeAwsCleanRoomsServiceProtectedjobsApi)
]
