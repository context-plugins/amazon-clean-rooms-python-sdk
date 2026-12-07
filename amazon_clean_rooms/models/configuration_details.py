from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .direct_analysis_configuration_details import (
    DirectAnalysisConfigurationDetails,
    DirectAnalysisConfigurationDetailsDict,
)


class ConfigurationDetails(SdkBaseModel):
    """Exactly one member is set."""

    direct_analysis_configuration_details: Optional[DirectAnalysisConfigurationDetails] = Field(
        default=UNSET, alias="directAnalysisConfigurationDetails"
    )


class ConfigurationDetailsDict(TypedDict):
    direct_analysis_configuration_details: NotRequired[DirectAnalysisConfigurationDetailsDict]
