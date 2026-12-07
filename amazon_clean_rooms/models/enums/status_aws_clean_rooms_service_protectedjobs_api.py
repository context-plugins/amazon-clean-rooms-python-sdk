from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCleanRoomsServiceProtectedjobsApi(str, Enum):
    """The status of the protected job."""

    SUBMITTED = "SUBMITTED"
    STARTED = "STARTED"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusAwsCleanRoomsServiceProtectedjobsApiOrStr: TypeAlias = Annotated[
    StatusAwsCleanRoomsServiceProtectedjobsApi | str, open_enum_validator(StatusAwsCleanRoomsServiceProtectedjobsApi)
]
