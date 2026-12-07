from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_summary import SchemaSummary, SchemaSummaryDict


class ListSchemasOutput(SdkBaseModel):
    schema_summaries: list[SchemaSummary] = Field(alias="schemaSummaries")
    """The retrieved list of schemas."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListSchemasOutputDict(TypedDict):
    schema_summaries: list[SchemaSummaryDict]
    next_token: NotRequired[str]
