from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_log_export_error import AnalysisLogExportError, AnalysisLogExportErrorDict
from .analysis_log_export_result_configuration import (
    AnalysisLogExportResultConfiguration,
    AnalysisLogExportResultConfigurationDict,
)
from .enums.status import StatusOrStr


class AnalysisLogExport(SdkBaseModel):
    analysis_log_export_id: str = Field(alias="analysisLogExportId")
    """The unique identifier of the analysis log export."""

    analysis_id: str = Field(alias="analysisId")
    """The unique identifier of the protected query that the analysis logs were exported for."""

    analysis_type: Literal["PROTECTED_QUERY"] = Field(default="PROTECTED_QUERY", alias="analysisType")
    """The type of analysis that the logs were exported for. Currently, only PROTECTED_QUERY is supported."""

    membership_id: str = Field(alias="membershipId")
    """The unique identifier of the membership that the analysis log export belongs to."""

    status: StatusOrStr
    """The status of the analysis log export. Possible values are: IN_PROGRESS – The export is currently running.
    SUCCESS – The export completed successfully. FAILED – The export failed. See the error field for details."""

    result_configuration: AnalysisLogExportResultConfiguration = Field(alias="resultConfiguration")
    create_time: str = Field(alias="createTime")
    """The time the analysis log export was created."""

    update_time: str = Field(alias="updateTime")
    """The time the analysis log export was last updated."""

    error: Optional[AnalysisLogExportError] = UNSET


class AnalysisLogExportDict(TypedDict):
    analysis_log_export_id: str
    analysis_id: str
    analysis_type: Literal["PROTECTED_QUERY"]
    membership_id: str
    status: StatusOrStr
    result_configuration: AnalysisLogExportResultConfigurationDict
    create_time: str
    update_time: str
    error: NotRequired[AnalysisLogExportErrorDict]
