from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_worker_compute_configuration import TypeWorkerComputeConfigurationOrStr
from .worker_compute_configuration_properties import (
    WorkerComputeConfigurationProperties,
    WorkerComputeConfigurationPropertiesDict,
)


class WorkerComputeConfiguration(SdkBaseModel):
    type_: Optional[TypeWorkerComputeConfigurationOrStr] = Field(default=UNSET, alias="type")
    """The worker compute configuration type."""

    number: Optional[int] = UNSET
    """The number of workers. SQL queries support a minimum value of 2 and a maximum value of 400. PySpark jobs support
    a minimum value of 4 and a maximum value of 128."""

    properties: Optional[WorkerComputeConfigurationProperties] = UNSET
    """Exactly one member is set."""


class WorkerComputeConfigurationDict(TypedDict):
    type_: NotRequired[TypeWorkerComputeConfigurationOrStr]
    number: NotRequired[int]
    properties: NotRequired[WorkerComputeConfigurationPropertiesDict]
