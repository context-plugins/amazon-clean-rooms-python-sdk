from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .privacy_budget_summary import PrivacyBudgetSummary, PrivacyBudgetSummaryDict


class ListPrivacyBudgetsOutput(SdkBaseModel):
    privacy_budget_summaries: list[PrivacyBudgetSummary] = Field(alias="privacyBudgetSummaries")
    """An array that summarizes the privacy budgets. The summary includes collaboration information, membership
    information, privacy budget template information, and privacy budget details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListPrivacyBudgetsOutputDict(TypedDict):
    privacy_budget_summaries: list[PrivacyBudgetSummaryDict]
    next_token: NotRequired[str]
