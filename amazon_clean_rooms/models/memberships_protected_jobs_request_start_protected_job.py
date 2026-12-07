from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_compute_configuration import ProtectedJobComputeConfiguration, ProtectedJobComputeConfigurationDict
from .protected_job_parameters import ProtectedJobParameters, ProtectedJobParametersDict
from .protected_job_result_configuration_input import (
    ProtectedJobResultConfigurationInput,
    ProtectedJobResultConfigurationInputDict,
)


class MembershipsProtectedJobsRequestStartProtectedJob(SdkBaseModel):
    type_: Literal["PYSPARK"] = Field(default="PYSPARK", alias="type")
    """The type of protected job to start."""

    job_parameters: ProtectedJobParameters = Field(alias="jobParameters")
    result_configuration: Optional[ProtectedJobResultConfigurationInput] = Field(
        default=UNSET, alias="resultConfiguration"
    )
    compute_configuration: Optional[ProtectedJobComputeConfiguration] = Field(
        default=UNSET, alias="computeConfiguration"
    )
    """Exactly one member is set."""

    job_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="jobComputePayerAccountId")
    """The account ID of the member that pays for the job compute costs."""


class MembershipsProtectedJobsRequestStartProtectedJobDict(TypedDict):
    type_: Literal["PYSPARK"]
    job_parameters: ProtectedJobParametersDict
    result_configuration: NotRequired[ProtectedJobResultConfigurationInputDict]
    compute_configuration: NotRequired[ProtectedJobComputeConfigurationDict]
    job_compute_payer_account_id: NotRequired[str]
