from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_worker_compute_configuration import (
    ProtectedJobWorkerComputeConfiguration,
    ProtectedJobWorkerComputeConfigurationDict,
)


class ProtectedJobComputeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    worker: Optional[ProtectedJobWorkerComputeConfiguration] = UNSET


class ProtectedJobComputeConfigurationDict(TypedDict):
    worker: NotRequired[ProtectedJobWorkerComputeConfigurationDict]
