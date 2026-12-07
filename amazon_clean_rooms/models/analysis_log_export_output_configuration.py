from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_log_export_s3_output_configuration import (
    AnalysisLogExportS3OutputConfiguration,
    AnalysisLogExportS3OutputConfigurationDict,
)


class AnalysisLogExportOutputConfiguration(SdkBaseModel):
    s3: AnalysisLogExportS3OutputConfiguration


class AnalysisLogExportOutputConfigurationDict(TypedDict):
    s3: AnalysisLogExportS3OutputConfigurationDict
