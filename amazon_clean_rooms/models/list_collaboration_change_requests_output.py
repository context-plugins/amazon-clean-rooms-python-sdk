from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_change_request_summary import (
    CollaborationChangeRequestSummary,
    CollaborationChangeRequestSummaryDict,
)


class ListCollaborationChangeRequestsOutput(SdkBaseModel):
    collaboration_change_request_summaries: list[CollaborationChangeRequestSummary] = Field(
        alias="collaborationChangeRequestSummaries"
    )
    """The list of collaboration change request summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListCollaborationChangeRequestsOutputDict(TypedDict):
    collaboration_change_request_summaries: list[CollaborationChangeRequestSummaryDict]
    next_token: NotRequired[str]
