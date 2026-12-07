from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_association_summary import (
    ConfiguredTableAssociationSummary,
    ConfiguredTableAssociationSummaryDict,
)


class ListConfiguredTableAssociationsOutput(SdkBaseModel):
    configured_table_association_summaries: list[ConfiguredTableAssociationSummary] = Field(
        alias="configuredTableAssociationSummaries"
    )
    """The retrieved list of configured table associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListConfiguredTableAssociationsOutputDict(TypedDict):
    configured_table_association_summaries: list[ConfiguredTableAssociationSummaryDict]
    next_token: NotRequired[str]
