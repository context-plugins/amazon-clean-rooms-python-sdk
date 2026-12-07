from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approval_status_details import ApprovalStatusDetails, ApprovalStatusDetailsDict
from .change import Change, ChangeDict
from .enums.status_collaboration_change_request import StatusCollaborationChangeRequestOrStr


class CollaborationChangeRequest(SdkBaseModel):
    id: str
    """The unique identifier for the change request."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier for the collaboration being modified."""

    create_time: str = Field(alias="createTime")
    """The time when the change request was created."""

    update_time: str = Field(alias="updateTime")
    """The time when the change request was last updated."""

    status: StatusCollaborationChangeRequestOrStr
    """The current status of the change request. Valid values are PENDING, APPROVED, DENIED, COMMITTED, and
    CANCELLED."""

    is_auto_approved: bool = Field(alias="isAutoApproved")
    """Whether the change request was automatically approved based on the collaboration's auto-approval settings."""

    changes: list[Change]
    """The list of changes specified in this change request."""

    approvals: Optional[dict[str, ApprovalStatusDetails]] = UNSET
    """A list of approval details from collaboration members, including approval status and multi-party approval
    workflow information."""


class CollaborationChangeRequestDict(TypedDict):
    id: str
    collaboration_id: str
    create_time: str
    update_time: str
    status: StatusCollaborationChangeRequestOrStr
    is_auto_approved: bool
    changes: list[ChangeDict]
    approvals: NotRequired[dict[str, ApprovalStatusDetailsDict]]
