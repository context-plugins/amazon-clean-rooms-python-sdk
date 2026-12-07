from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCollaborationChangeRequestSummary(str, Enum):
    """The current status of the change request."""

    PENDING = "PENDING"
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    DENIED = "DENIED"
    COMMITTED = "COMMITTED"

    __str__ = str.__str__


StatusCollaborationChangeRequestSummaryOrStr: TypeAlias = Annotated[
    StatusCollaborationChangeRequestSummary | str, open_enum_validator(StatusCollaborationChangeRequestSummary)
]
