from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_log_export_result_configuration import (
    AnalysisLogExportResultConfiguration,
    AnalysisLogExportResultConfigurationDict,
)


class MembershipsAnalysislogexportsRequest(SdkBaseModel):
    analysis_id: str = Field(alias="analysisId")
    """The unique identifier of the protected query that you want to export the analysis logs for."""

    analysis_type: Literal["PROTECTED_QUERY"] = Field(default="PROTECTED_QUERY", alias="analysisType")
    """The type of analysis that the logs are exported for. Currently, only PROTECTED_QUERY is supported."""

    result_configuration: AnalysisLogExportResultConfiguration = Field(alias="resultConfiguration")


class MembershipsAnalysislogexportsRequestDict(TypedDict):
    analysis_id: str
    analysis_type: Literal["PROTECTED_QUERY"]
    result_configuration: AnalysisLogExportResultConfigurationDict
