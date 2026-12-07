from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_protected_query_output_configuration import (
    MembershipProtectedQueryOutputConfiguration,
    MembershipProtectedQueryOutputConfigurationDict,
)


class MembershipProtectedQueryResultConfiguration(SdkBaseModel):
    output_configuration: MembershipProtectedQueryOutputConfiguration = Field(alias="outputConfiguration")
    """Exactly one member is set."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The unique ARN for an IAM role that is used by Clean Rooms to write protected query results to the result
    location, given by the member who can receive results."""


class MembershipProtectedQueryResultConfigurationDict(TypedDict):
    output_configuration: MembershipProtectedQueryOutputConfigurationDict
    role_arn: NotRequired[str]
