from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_summary import MembershipSummary, MembershipSummaryDict


class ListMembershipsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    membership_summaries: list[MembershipSummary] = Field(alias="membershipSummaries")
    """The list of memberships returned from the ListMemberships operation."""


class ListMembershipsOutputDict(TypedDict):
    next_token: NotRequired[str]
    membership_summaries: list[MembershipSummaryDict]
