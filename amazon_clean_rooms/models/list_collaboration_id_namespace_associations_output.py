from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_id_namespace_association_summary import (
    CollaborationIdNamespaceAssociationSummary,
    CollaborationIdNamespaceAssociationSummaryDict,
)


class ListCollaborationIdNamespaceAssociationsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token value provided to access the next page of results."""

    collaboration_id_namespace_association_summaries: list[CollaborationIdNamespaceAssociationSummary] = Field(
        alias="collaborationIdNamespaceAssociationSummaries"
    )
    """The summary information of the collaboration ID namespace associations that you requested."""


class ListCollaborationIdNamespaceAssociationsOutputDict(TypedDict):
    next_token: NotRequired[str]
    collaboration_id_namespace_association_summaries: list[CollaborationIdNamespaceAssociationSummaryDict]
