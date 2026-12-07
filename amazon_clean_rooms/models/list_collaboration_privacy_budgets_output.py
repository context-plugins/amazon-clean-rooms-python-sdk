from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_privacy_budget_summary import (
    CollaborationPrivacyBudgetSummary,
    CollaborationPrivacyBudgetSummaryDict,
)


class ListCollaborationPrivacyBudgetsOutput(SdkBaseModel):
    collaboration_privacy_budget_summaries: list[CollaborationPrivacyBudgetSummary] = Field(
        alias="collaborationPrivacyBudgetSummaries"
    )
    """Summaries of the collaboration privacy budgets."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListCollaborationPrivacyBudgetsOutputDict(TypedDict):
    collaboration_privacy_budget_summaries: list[CollaborationPrivacyBudgetSummaryDict]
    next_token: NotRequired[str]
