from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCollaborationChangeRequest(str, Enum):
    """The current status of the change request. Valid values are PENDING, APPROVED, DENIED, COMMITTED, and
    CANCELLED."""

    PENDING = "PENDING"
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    DENIED = "DENIED"
    COMMITTED = "COMMITTED"

    __str__ = str.__str__


StatusCollaborationChangeRequestOrStr: TypeAlias = Annotated[
    StatusCollaborationChangeRequest | str, open_enum_validator(StatusCollaborationChangeRequest)
]
