from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_privacy_budget_template_summary import (
    CollaborationPrivacyBudgetTemplateSummary,
    CollaborationPrivacyBudgetTemplateSummaryDict,
)


class ListCollaborationPrivacyBudgetTemplatesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    collaboration_privacy_budget_template_summaries: list[CollaborationPrivacyBudgetTemplateSummary] = Field(
        alias="collaborationPrivacyBudgetTemplateSummaries"
    )
    """An array that summarizes the collaboration privacy budget templates. The summary includes collaboration
    information, creation information, the privacy budget type."""


class ListCollaborationPrivacyBudgetTemplatesOutputDict(TypedDict):
    next_token: NotRequired[str]
    collaboration_privacy_budget_template_summaries: list[CollaborationPrivacyBudgetTemplateSummaryDict]
