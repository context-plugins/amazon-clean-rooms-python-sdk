from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action import ActionOrStr


class CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest(SdkBaseModel):
    action: ActionOrStr
    """The action to perform on the change request. Valid values include APPROVE (approve the change), DENY (reject the
    change), CANCEL (cancel the request), and COMMIT (commit after the request is approved). For change requests without
    automatic approval, a member in the collaboration can manually APPROVE or DENY a change request. The collaboration
    owner can manually CANCEL or COMMIT a change request."""


class CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict(TypedDict):
    action: ActionOrStr
