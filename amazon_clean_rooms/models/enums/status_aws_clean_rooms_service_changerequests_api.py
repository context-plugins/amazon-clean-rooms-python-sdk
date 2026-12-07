from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCleanRoomsServiceChangerequestsApi(str, Enum):
    """The approval status of a member's vote on the change request. Valid values are PENDING (if they haven't voted),
    APPROVED, or DENIED."""

    APPROVED = "APPROVED"
    DENIED = "DENIED"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusAwsCleanRoomsServiceChangerequestsApiOrStr: TypeAlias = Annotated[
    StatusAwsCleanRoomsServiceChangerequestsApi | str, open_enum_validator(StatusAwsCleanRoomsServiceChangerequestsApi)
]
