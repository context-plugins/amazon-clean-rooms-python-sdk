from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListCollaborationChangeRequests(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    DENIED = "DENIED"
    COMMITTED = "COMMITTED"

    __str__ = str.__str__


StatusListCollaborationChangeRequestsOrStr: TypeAlias = Annotated[
    StatusListCollaborationChangeRequests | str, open_enum_validator(StatusListCollaborationChangeRequests)
]
