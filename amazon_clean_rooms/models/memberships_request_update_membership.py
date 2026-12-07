from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_log_status import JobLogStatusOrStr
from .enums.query_log_status_aws_clean_rooms_service_memberships_api import (
    QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr,
)
from .membership_protected_job_result_configuration import (
    MembershipProtectedJobResultConfiguration,
    MembershipProtectedJobResultConfigurationDict,
)
from .membership_protected_query_result_configuration import (
    MembershipProtectedQueryResultConfiguration,
    MembershipProtectedQueryResultConfigurationDict,
)
from .update_membership_payment_configuration import (
    UpdateMembershipPaymentConfiguration,
    UpdateMembershipPaymentConfigurationDict,
)


class MembershipsRequestUpdateMembership(SdkBaseModel):
    query_log_status: Optional[QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr] = Field(
        default=UNSET, alias="queryLogStatus"
    )
    """An indicator as to whether query logging has been enabled or disabled for the membership. When ENABLED, Clean
    Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch
    Logs. The default value is DISABLED."""

    job_log_status: Optional[JobLogStatusOrStr] = Field(default=UNSET, alias="jobLogStatus")
    """An indicator as to whether job logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs.
    The default value is DISABLED."""

    default_result_configuration: Optional[MembershipProtectedQueryResultConfiguration] = Field(
        default=UNSET, alias="defaultResultConfiguration"
    )
    default_job_result_configuration: Optional[MembershipProtectedJobResultConfiguration] = Field(
        default=UNSET, alias="defaultJobResultConfiguration"
    )
    membership_payment_configuration: Optional[UpdateMembershipPaymentConfiguration] = Field(
        default=UNSET, alias="membershipPaymentConfiguration"
    )


class MembershipsRequestUpdateMembershipDict(TypedDict):
    query_log_status: NotRequired[QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr]
    job_log_status: NotRequired[JobLogStatusOrStr]
    default_result_configuration: NotRequired[MembershipProtectedQueryResultConfigurationDict]
    default_job_result_configuration: NotRequired[MembershipProtectedJobResultConfigurationDict]
    membership_payment_configuration: NotRequired[UpdateMembershipPaymentConfigurationDict]
