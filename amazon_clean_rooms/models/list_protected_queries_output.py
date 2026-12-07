from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_query_summary import ProtectedQuerySummary, ProtectedQuerySummaryDict


class ListProtectedQueriesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    protected_queries: list[ProtectedQuerySummary] = Field(alias="protectedQueries")
    """A list of protected queries."""


class ListProtectedQueriesOutputDict(TypedDict):
    next_token: NotRequired[str]
    protected_queries: list[ProtectedQuerySummaryDict]
