from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_log_export_output_configuration import (
    AnalysisLogExportOutputConfiguration,
    AnalysisLogExportOutputConfigurationDict,
)


class AnalysisLogExportResultConfiguration(SdkBaseModel):
    output_configuration: AnalysisLogExportOutputConfiguration = Field(alias="outputConfiguration")


class AnalysisLogExportResultConfigurationDict(TypedDict):
    output_configuration: AnalysisLogExportOutputConfigurationDict
