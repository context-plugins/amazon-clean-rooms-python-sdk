from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_configured_audience_model_association_summary import (
    CollaborationConfiguredAudienceModelAssociationSummary,
    CollaborationConfiguredAudienceModelAssociationSummaryDict,
)


class ListCollaborationConfiguredAudienceModelAssociationsOutput(SdkBaseModel):
    collaboration_configured_audience_model_association_summaries: list[
        CollaborationConfiguredAudienceModelAssociationSummary
    ] = Field(alias="collaborationConfiguredAudienceModelAssociationSummaries")
    """The metadata of the configured audience model association within a collaboration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListCollaborationConfiguredAudienceModelAssociationsOutputDict(TypedDict):
    collaboration_configured_audience_model_association_summaries: list[
        CollaborationConfiguredAudienceModelAssociationSummaryDict
    ]
    next_token: NotRequired[str]
