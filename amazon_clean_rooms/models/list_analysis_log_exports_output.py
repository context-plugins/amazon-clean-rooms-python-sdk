from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_log_export_summary import AnalysisLogExportSummary, AnalysisLogExportSummaryDict


class ListAnalysisLogExportsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    analysis_log_exports: list[AnalysisLogExportSummary] = Field(alias="analysisLogExports")
    """A list of analysis log exports."""


class ListAnalysisLogExportsOutputDict(TypedDict):
    next_token: NotRequired[str]
    analysis_log_exports: list[AnalysisLogExportSummaryDict]
