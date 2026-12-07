from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_summary import ConfiguredTableSummary, ConfiguredTableSummaryDict


class ListConfiguredTablesOutput(SdkBaseModel):
    configured_table_summaries: list[ConfiguredTableSummary] = Field(alias="configuredTableSummaries")
    """The configured tables listed by the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListConfiguredTablesOutputDict(TypedDict):
    configured_table_summaries: list[ConfiguredTableSummaryDict]
    next_token: NotRequired[str]
