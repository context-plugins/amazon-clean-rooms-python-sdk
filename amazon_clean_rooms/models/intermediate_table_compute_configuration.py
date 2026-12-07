from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .worker_compute_configuration import WorkerComputeConfiguration, WorkerComputeConfigurationDict


class IntermediateTableComputeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    query_compute_configuration: Optional[WorkerComputeConfiguration] = Field(
        default=UNSET, alias="queryComputeConfiguration"
    )


class IntermediateTableComputeConfigurationDict(TypedDict):
    query_compute_configuration: NotRequired[WorkerComputeConfigurationDict]
