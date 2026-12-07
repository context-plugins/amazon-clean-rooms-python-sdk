from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .worker_compute_configuration import WorkerComputeConfiguration, WorkerComputeConfigurationDict


class ComputeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    worker: Optional[WorkerComputeConfiguration] = UNSET


class ComputeConfigurationDict(TypedDict):
    worker: NotRequired[WorkerComputeConfigurationDict]
