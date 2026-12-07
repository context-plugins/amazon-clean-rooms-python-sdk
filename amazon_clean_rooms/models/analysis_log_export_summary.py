from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_analysis_log_export_summary import StatusAnalysisLogExportSummaryOrStr


class AnalysisLogExportSummary(SdkBaseModel):
    analysis_log_export_id: str = Field(alias="analysisLogExportId")
    """The unique identifier of the analysis log export."""

    analysis_id: str = Field(alias="analysisId")
    """The unique identifier of the protected query that the analysis logs were exported for."""

    analysis_type: Literal["PROTECTED_QUERY"] = Field(default="PROTECTED_QUERY", alias="analysisType")
    """The type of analysis that the logs were exported for. Currently, only PROTECTED_QUERY is supported."""

    status: StatusAnalysisLogExportSummaryOrStr
    """The status of the analysis log export. Possible values are: IN_PROGRESS – The export is currently running.
    SUCCESS – The export completed successfully. FAILED – The export failed."""

    create_time: str = Field(alias="createTime")
    """The time the analysis log export was created."""


class AnalysisLogExportSummaryDict(TypedDict):
    analysis_log_export_id: str
    analysis_id: str
    analysis_type: Literal["PROTECTED_QUERY"]
    status: StatusAnalysisLogExportSummaryOrStr
    create_time: str
