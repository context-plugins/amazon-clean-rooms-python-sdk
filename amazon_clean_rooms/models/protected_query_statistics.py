from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billed_resource_utilization import BilledResourceUtilization, BilledResourceUtilizationDict


class ProtectedQueryStatistics(SdkBaseModel):
    total_duration_in_millis: Optional[int] = Field(default=UNSET, alias="totalDurationInMillis")
    """The duration of the protected query, from creation until query completion, in milliseconds."""

    billed_resource_utilization: Optional[BilledResourceUtilization] = Field(
        default=UNSET, alias="billedResourceUtilization"
    )


class ProtectedQueryStatisticsDict(TypedDict):
    total_duration_in_millis: NotRequired[int]
    billed_resource_utilization: NotRequired[BilledResourceUtilizationDict]
