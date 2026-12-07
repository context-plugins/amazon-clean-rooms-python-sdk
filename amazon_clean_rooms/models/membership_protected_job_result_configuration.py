from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .membership_protected_job_output_configuration import (
    MembershipProtectedJobOutputConfiguration,
    MembershipProtectedJobOutputConfigurationDict,
)


class MembershipProtectedJobResultConfiguration(SdkBaseModel):
    output_configuration: MembershipProtectedJobOutputConfiguration = Field(alias="outputConfiguration")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The unique ARN for an IAM role that is used by Clean Rooms to write protected job results to the result location,
    given by the member who can receive results."""


class MembershipProtectedJobResultConfigurationDict(TypedDict):
    output_configuration: MembershipProtectedJobOutputConfigurationDict
    role_arn: str
