from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_configuration_details import ProtectedJobConfigurationDetails, ProtectedJobConfigurationDetailsDict


class ProtectedJobReceiverConfiguration(SdkBaseModel):
    analysis_type: Literal["DIRECT_ANALYSIS"] = Field(default="DIRECT_ANALYSIS", alias="analysisType")
    """The analysis type for the protected job receiver configuration."""

    configuration_details: Optional[ProtectedJobConfigurationDetails] = Field(
        default=UNSET, alias="configurationDetails"
    )
    """Exactly one member is set."""


class ProtectedJobReceiverConfigurationDict(TypedDict):
    analysis_type: Literal["DIRECT_ANALYSIS"]
    configuration_details: NotRequired[ProtectedJobConfigurationDetailsDict]
