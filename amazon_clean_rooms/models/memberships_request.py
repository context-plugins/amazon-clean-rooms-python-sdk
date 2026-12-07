from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_log_status import JobLogStatusOrStr
from .enums.query_log_status_aws_clean_rooms_service_memberships_api import (
    QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr,
)
from .membership_payment_configuration import MembershipPaymentConfiguration, MembershipPaymentConfigurationDict
from .membership_protected_job_result_configuration import (
    MembershipProtectedJobResultConfiguration,
    MembershipProtectedJobResultConfigurationDict,
)
from .membership_protected_query_result_configuration import (
    MembershipProtectedQueryResultConfiguration,
    MembershipProtectedQueryResultConfigurationDict,
)


class MembershipsRequest(SdkBaseModel):
    collaboration_identifier: str = Field(alias="collaborationIdentifier")
    """The unique ID for the associated collaboration."""

    query_log_status: QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr = Field(alias="queryLogStatus")
    """An indicator as to whether query logging has been enabled or disabled for the membership. When ENABLED, Clean
    Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch
    Logs. The default value is DISABLED."""

    job_log_status: Optional[JobLogStatusOrStr] = Field(default=UNSET, alias="jobLogStatus")
    """An indicator as to whether job logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs.
    The default value is DISABLED."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    default_result_configuration: Optional[MembershipProtectedQueryResultConfiguration] = Field(
        default=UNSET, alias="defaultResultConfiguration"
    )
    default_job_result_configuration: Optional[MembershipProtectedJobResultConfiguration] = Field(
        default=UNSET, alias="defaultJobResultConfiguration"
    )
    payment_configuration: Optional[MembershipPaymentConfiguration] = Field(default=UNSET, alias="paymentConfiguration")
    is_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="isMetricsEnabled")
    """An indicator as to whether Amazon CloudWatch metrics have been enabled or disabled for the membership. Amazon
    CloudWatch metrics are only available when the collaboration has metrics enabled. This option can be set by
    collaboration members who have the ability to run queries (analysis runners) or by members who are configured as
    payers. When true, metrics about query execution are collected in Amazon CloudWatch. The default value is false."""


class MembershipsRequestDict(TypedDict):
    collaboration_identifier: str
    query_log_status: QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr
    job_log_status: NotRequired[JobLogStatusOrStr]
    tags: NotRequired[dict[str, str]]
    default_result_configuration: NotRequired[MembershipProtectedQueryResultConfigurationDict]
    default_job_result_configuration: NotRequired[MembershipProtectedJobResultConfigurationDict]
    payment_configuration: NotRequired[MembershipPaymentConfigurationDict]
    is_metrics_enabled: NotRequired[bool]
