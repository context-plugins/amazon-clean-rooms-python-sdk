from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembershipsProtectedJobsRequest(SdkBaseModel):
    target_status: Literal["CANCELLED"] = Field(default="CANCELLED", alias="targetStatus")
    """The target status of a protected job. Used to update the execution status of a currently running job."""


class MembershipsProtectedJobsRequestDict(TypedDict):
    target_status: Literal["CANCELLED"]
