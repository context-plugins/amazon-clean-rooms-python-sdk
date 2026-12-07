from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration import Collaboration, CollaborationDict


class GetCollaborationOutput(SdkBaseModel):
    collaboration: Collaboration


class GetCollaborationOutputDict(TypedDict):
    collaboration: CollaborationDict
