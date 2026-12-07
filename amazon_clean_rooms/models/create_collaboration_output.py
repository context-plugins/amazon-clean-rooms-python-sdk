from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration import Collaboration, CollaborationDict


class CreateCollaborationOutput(SdkBaseModel):
    collaboration: Collaboration


class CreateCollaborationOutputDict(TypedDict):
    collaboration: CollaborationDict
