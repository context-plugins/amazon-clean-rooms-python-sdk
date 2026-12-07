from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .change_input import ChangeInput, ChangeInputDict


class CollaborationsChangeRequestsRequest(SdkBaseModel):
    changes: list[ChangeInput]
    """The list of changes to apply to the collaboration. Each change specifies the type of modification and the details
    of what should be changed."""


class CollaborationsChangeRequestsRequestDict(TypedDict):
    changes: list[ChangeInputDict]
