from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_summary import CollaborationSummary, CollaborationSummaryDict


class ListCollaborationsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    collaboration_list: list[CollaborationSummary] = Field(alias="collaborationList")
    """The list of collaborations."""


class ListCollaborationsOutputDict(TypedDict):
    next_token: NotRequired[str]
    collaboration_list: list[CollaborationSummaryDict]
