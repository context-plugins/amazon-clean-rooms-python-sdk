from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_clean_rooms_service_protectedjobs_api import TypeAwsCleanRoomsServiceProtectedjobsApiOrStr
from .worker_compute_configuration_properties import (
    WorkerComputeConfigurationProperties,
    WorkerComputeConfigurationPropertiesDict,
)


class ProtectedJobWorkerComputeConfiguration(SdkBaseModel):
    type_: TypeAwsCleanRoomsServiceProtectedjobsApiOrStr = Field(alias="type")
    """The worker compute configuration type."""

    number: int
    """The number of workers for a PySpark job."""

    properties: Optional[WorkerComputeConfigurationProperties] = UNSET
    """Exactly one member is set."""


class ProtectedJobWorkerComputeConfigurationDict(TypedDict):
    type_: TypeAwsCleanRoomsServiceProtectedjobsApiOrStr
    number: int
    properties: NotRequired[WorkerComputeConfigurationPropertiesDict]
