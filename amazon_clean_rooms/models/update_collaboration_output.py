from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration import Collaboration, CollaborationDict


class UpdateCollaborationOutput(SdkBaseModel):
    collaboration: Collaboration


class UpdateCollaborationOutputDict(TypedDict):
    collaboration: CollaborationDict
