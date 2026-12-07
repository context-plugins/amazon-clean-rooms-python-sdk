from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_namespace_association_summary import IdNamespaceAssociationSummary, IdNamespaceAssociationSummaryDict


class ListIdNamespaceAssociationsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token value provided to access the next page of results."""

    id_namespace_association_summaries: list[IdNamespaceAssociationSummary] = Field(
        alias="idNamespaceAssociationSummaries"
    )
    """The summary information of the ID namespace associations that you requested."""


class ListIdNamespaceAssociationsOutputDict(TypedDict):
    next_token: NotRequired[str]
    id_namespace_association_summaries: list[IdNamespaceAssociationSummaryDict]
