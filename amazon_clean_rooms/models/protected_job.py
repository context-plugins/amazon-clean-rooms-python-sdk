from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_clean_rooms_service_protectedjobs_api import StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
from .protected_job_compute_configuration import ProtectedJobComputeConfiguration, ProtectedJobComputeConfigurationDict
from .protected_job_error import ProtectedJobError, ProtectedJobErrorDict
from .protected_job_parameters import ProtectedJobParameters, ProtectedJobParametersDict
from .protected_job_result import ProtectedJobResult, ProtectedJobResultDict
from .protected_job_result_configuration_output import (
    ProtectedJobResultConfigurationOutput,
    ProtectedJobResultConfigurationOutputDict,
)
from .protected_job_statistics import ProtectedJobStatistics, ProtectedJobStatisticsDict


class ProtectedJob(SdkBaseModel):
    id: str
    """The identifier for a protected job instance."""

    membership_id: str = Field(alias="membershipId")
    """he identifier for the membership."""

    membership_arn: str = Field(alias="membershipArn")
    """The ARN of the membership."""

    create_time: str = Field(alias="createTime")
    """The creation time of the protected job."""

    job_parameters: Optional[ProtectedJobParameters] = Field(default=UNSET, alias="jobParameters")
    status: StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
    """The status of the protected job."""

    result_configuration: Optional[ProtectedJobResultConfigurationOutput] = Field(
        default=UNSET, alias="resultConfiguration"
    )
    statistics: Optional[ProtectedJobStatistics] = UNSET
    result: Optional[ProtectedJobResult] = UNSET
    error: Optional[ProtectedJobError] = UNSET
    compute_configuration: Optional[ProtectedJobComputeConfiguration] = Field(
        default=UNSET, alias="computeConfiguration"
    )
    """Exactly one member is set."""

    job_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="jobComputePayerAccountId")
    """The account ID of the member that pays for the job compute costs."""


class ProtectedJobDict(TypedDict):
    id: str
    membership_id: str
    membership_arn: str
    create_time: str
    job_parameters: NotRequired[ProtectedJobParametersDict]
    status: StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
    result_configuration: NotRequired[ProtectedJobResultConfigurationOutputDict]
    statistics: NotRequired[ProtectedJobStatisticsDict]
    result: NotRequired[ProtectedJobResultDict]
    error: NotRequired[ProtectedJobErrorDict]
    compute_configuration: NotRequired[ProtectedJobComputeConfigurationDict]
    job_compute_payer_account_id: NotRequired[str]
