from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_version_summary import IntermediateTableVersionSummary, IntermediateTableVersionSummaryDict


class ListIntermediateTableVersionsOutput(SdkBaseModel):
    intermediate_table_version_summaries: list[IntermediateTableVersionSummary] = Field(
        alias="intermediateTableVersionSummaries"
    )
    """The list of intermediate table version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListIntermediateTableVersionsOutputDict(TypedDict):
    intermediate_table_version_summaries: list[IntermediateTableVersionSummaryDict]
    next_token: NotRequired[str]
