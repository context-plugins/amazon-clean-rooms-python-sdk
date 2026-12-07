from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .privacy_budget_template_summary import PrivacyBudgetTemplateSummary, PrivacyBudgetTemplateSummaryDict


class ListPrivacyBudgetTemplatesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    privacy_budget_template_summaries: list[PrivacyBudgetTemplateSummary] = Field(
        alias="privacyBudgetTemplateSummaries"
    )
    """An array that summarizes the privacy budget templates. The summary includes collaboration information, creation
    information, and privacy budget type."""


class ListPrivacyBudgetTemplatesOutputDict(TypedDict):
    next_token: NotRequired[str]
    privacy_budget_template_summaries: list[PrivacyBudgetTemplateSummaryDict]
