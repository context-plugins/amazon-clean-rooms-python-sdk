from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_log_export import AnalysisLogExport, AnalysisLogExportDict


class StartAnalysisLogExportOutput(SdkBaseModel):
    analysis_log_export: AnalysisLogExport = Field(alias="analysisLogExport")


class StartAnalysisLogExportOutputDict(TypedDict):
    analysis_log_export: AnalysisLogExportDict
