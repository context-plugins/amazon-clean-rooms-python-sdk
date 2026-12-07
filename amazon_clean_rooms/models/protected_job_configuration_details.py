from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_direct_analysis_configuration_details import (
    ProtectedJobDirectAnalysisConfigurationDetails,
    ProtectedJobDirectAnalysisConfigurationDetailsDict,
)


class ProtectedJobConfigurationDetails(SdkBaseModel):
    """Exactly one member is set."""

    direct_analysis_configuration_details: Optional[ProtectedJobDirectAnalysisConfigurationDetails] = Field(
        default=UNSET, alias="directAnalysisConfigurationDetails"
    )


class ProtectedJobConfigurationDetailsDict(TypedDict):
    direct_analysis_configuration_details: NotRequired[ProtectedJobDirectAnalysisConfigurationDetailsDict]
