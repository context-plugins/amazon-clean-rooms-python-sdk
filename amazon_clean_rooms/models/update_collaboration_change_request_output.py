from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration_change_request import CollaborationChangeRequest, CollaborationChangeRequestDict


class UpdateCollaborationChangeRequestOutput(SdkBaseModel):
    collaboration_change_request: CollaborationChangeRequest = Field(alias="collaborationChangeRequest")


class UpdateCollaborationChangeRequestOutputDict(TypedDict):
    collaboration_change_request: CollaborationChangeRequestDict
