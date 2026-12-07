from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_aws_clean_rooms_service_changerequests_api import StatusAwsCleanRoomsServiceChangerequestsApiOrStr


class ApprovalStatusDetails(SdkBaseModel):
    status: StatusAwsCleanRoomsServiceChangerequestsApiOrStr
    """The approval status of a member's vote on the change request. Valid values are PENDING (if they haven't voted),
    APPROVED, or DENIED."""


class ApprovalStatusDetailsDict(TypedDict):
    status: StatusAwsCleanRoomsServiceChangerequestsApiOrStr
