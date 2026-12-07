from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_analysis_template_summary import (
    CollaborationAnalysisTemplateSummary,
    CollaborationAnalysisTemplateSummaryDict,
)


class ListCollaborationAnalysisTemplatesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    collaboration_analysis_template_summaries: list[CollaborationAnalysisTemplateSummary] = Field(
        alias="collaborationAnalysisTemplateSummaries"
    )
    """The metadata of the analysis template within a collaboration."""


class ListCollaborationAnalysisTemplatesOutputDict(TypedDict):
    next_token: NotRequired[str]
    collaboration_analysis_template_summaries: list[CollaborationAnalysisTemplateSummaryDict]
