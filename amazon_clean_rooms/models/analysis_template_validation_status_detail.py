from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_template_validation_status_reason import (
    AnalysisTemplateValidationStatusReason,
    AnalysisTemplateValidationStatusReasonDict,
)
from .enums.status_aws_clean_rooms_service_analysistemplates_api import (
    StatusAwsCleanRoomsServiceAnalysistemplatesApiOrStr,
)


class AnalysisTemplateValidationStatusDetail(SdkBaseModel):
    type_: Literal["DIFFERENTIAL_PRIVACY"] = Field(default="DIFFERENTIAL_PRIVACY", alias="type")
    """The type of validation that was performed."""

    status: StatusAwsCleanRoomsServiceAnalysistemplatesApiOrStr
    """The status of the validation."""

    reasons: Optional[list[AnalysisTemplateValidationStatusReason]] = UNSET
    """The reasons for the validation results."""


class AnalysisTemplateValidationStatusDetailDict(TypedDict):
    type_: Literal["DIFFERENTIAL_PRIVACY"]
    status: StatusAwsCleanRoomsServiceAnalysistemplatesApiOrStr
    reasons: NotRequired[list[AnalysisTemplateValidationStatusReasonDict]]
