from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_template_summary import AnalysisTemplateSummary, AnalysisTemplateSummaryDict


class ListAnalysisTemplatesOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    analysis_template_summaries: list[AnalysisTemplateSummary] = Field(alias="analysisTemplateSummaries")
    """Lists analysis template metadata."""


class ListAnalysisTemplatesOutputDict(TypedDict):
    next_token: NotRequired[str]
    analysis_template_summaries: list[AnalysisTemplateSummaryDict]
