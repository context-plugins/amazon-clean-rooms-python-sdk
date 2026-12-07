from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_audience_model_association_summary import (
    ConfiguredAudienceModelAssociationSummary,
    ConfiguredAudienceModelAssociationSummaryDict,
)


class ListConfiguredAudienceModelAssociationsOutput(SdkBaseModel):
    configured_audience_model_association_summaries: list[ConfiguredAudienceModelAssociationSummary] = Field(
        alias="configuredAudienceModelAssociationSummaries"
    )
    """Summaries of the configured audience model associations that you requested."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token value provided to access the next page of results."""


class ListConfiguredAudienceModelAssociationsOutputDict(TypedDict):
    configured_audience_model_association_summaries: list[ConfiguredAudienceModelAssociationSummaryDict]
    next_token: NotRequired[str]
