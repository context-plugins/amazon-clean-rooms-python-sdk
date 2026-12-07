from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_clean_rooms_service_protectedjobs_api import StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
from .protected_job_receiver_configuration import (
    ProtectedJobReceiverConfiguration,
    ProtectedJobReceiverConfigurationDict,
)


class ProtectedJobSummary(SdkBaseModel):
    id: str
    """The ID of the protected job."""

    membership_id: str = Field(alias="membershipId")
    """The unique ID for the membership that initiated the protected job."""

    membership_arn: str = Field(alias="membershipArn")
    """The unique ARN for the membership that initiated the protected job."""

    create_time: str = Field(alias="createTime")
    """The time the protected job was created."""

    status: StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
    """The status of the protected job."""

    receiver_configurations: list[ProtectedJobReceiverConfiguration] = Field(alias="receiverConfigurations")
    """The receiver configurations for the protected job."""

    job_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="jobComputePayerAccountId")
    """The account ID of the member that pays for the job compute costs."""


class ProtectedJobSummaryDict(TypedDict):
    id: str
    membership_id: str
    membership_arn: str
    create_time: str
    status: StatusAwsCleanRoomsServiceProtectedjobsApiOrStr
    receiver_configurations: list[ProtectedJobReceiverConfigurationDict]
    job_compute_payer_account_id: NotRequired[str]
