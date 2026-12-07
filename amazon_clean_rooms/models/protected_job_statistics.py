from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billed_job_resource_utilization import BilledJobResourceUtilization, BilledJobResourceUtilizationDict


class ProtectedJobStatistics(SdkBaseModel):
    total_duration_in_millis: Optional[int] = Field(default=UNSET, alias="totalDurationInMillis")
    """The duration of the protected job, from creation until job completion, in milliseconds."""

    billed_resource_utilization: Optional[BilledJobResourceUtilization] = Field(
        default=UNSET, alias="billedResourceUtilization"
    )


class ProtectedJobStatisticsDict(TypedDict):
    total_duration_in_millis: NotRequired[int]
    billed_resource_utilization: NotRequired[BilledJobResourceUtilizationDict]
