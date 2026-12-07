from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCleanRoomsServiceAnalysistemplatesApi(str, Enum):
    """The status of the validation."""

    VALID = "VALID"
    INVALID = "INVALID"
    UNABLE_TO_VALIDATE = "UNABLE_TO_VALIDATE"

    __str__ = str.__str__


StatusAwsCleanRoomsServiceAnalysistemplatesApiOrStr: TypeAlias = Annotated[
    StatusAwsCleanRoomsServiceAnalysistemplatesApi | str,
    open_enum_validator(StatusAwsCleanRoomsServiceAnalysistemplatesApi),
]
