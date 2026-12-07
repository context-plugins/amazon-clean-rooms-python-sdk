from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_summary import IntermediateTableSummary, IntermediateTableSummaryDict


class ListIntermediateTablesOutput(SdkBaseModel):
    intermediate_table_summaries: list[IntermediateTableSummary] = Field(alias="intermediateTableSummaries")
    """The list of intermediate table summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListIntermediateTablesOutputDict(TypedDict):
    intermediate_table_summaries: list[IntermediateTableSummaryDict]
    next_token: NotRequired[str]
