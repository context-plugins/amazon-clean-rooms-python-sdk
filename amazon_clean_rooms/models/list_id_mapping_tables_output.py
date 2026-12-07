from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_table_summary import IdMappingTableSummary, IdMappingTableSummaryDict


class ListIdMappingTablesOutput(SdkBaseModel):
    id_mapping_table_summaries: list[IdMappingTableSummary] = Field(alias="idMappingTableSummaries")
    """The summary information of the ID mapping tables that you requested."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token value provided to access the next page of results."""


class ListIdMappingTablesOutputDict(TypedDict):
    id_mapping_table_summaries: list[IdMappingTableSummaryDict]
    next_token: NotRequired[str]
