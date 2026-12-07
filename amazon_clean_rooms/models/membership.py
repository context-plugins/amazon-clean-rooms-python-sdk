from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_log_status import JobLogStatusOrStr
from .enums.member_ability import MemberAbilityOrStr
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
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict


class Membership(SdkBaseModel):
    id: str
    """The unique ID of the membership."""

    arn: str
    """The unique ARN for the membership."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the membership's associated collaboration."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the membership's collaboration."""

    collaboration_creator_account_id: str = Field(alias="collaborationCreatorAccountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    collaboration_creator_display_name: str = Field(alias="collaborationCreatorDisplayName")
    """The display name of the collaboration creator."""

    collaboration_name: str = Field(alias="collaborationName")
    """The name of the membership's collaboration."""

    create_time: str = Field(alias="createTime")
    """The time when the membership was created."""

    update_time: str = Field(alias="updateTime")
    """The time the membership metadata was last updated."""

    status: str
    """The status of the membership."""

    member_abilities: list[MemberAbilityOrStr] = Field(alias="memberAbilities")
    """The abilities granted to the collaboration member."""

    ml_member_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="mlMemberAbilities")
    query_log_status: QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr = Field(alias="queryLogStatus")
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
    payment_configuration: MembershipPaymentConfiguration = Field(alias="paymentConfiguration")
    is_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="isMetricsEnabled")
    """An indicator as to whether Amazon CloudWatch metrics are enabled for the membership. When true, metrics about
    query execution are collected in Amazon CloudWatch."""


class MembershipDict(TypedDict):
    id: str
    arn: str
    collaboration_arn: str
    collaboration_id: str
    collaboration_creator_account_id: str
    collaboration_creator_display_name: str
    collaboration_name: str
    create_time: str
    update_time: str
    status: str
    member_abilities: list[MemberAbilityOrStr]
    ml_member_abilities: NotRequired[MlMemberAbilitiesDict]
    query_log_status: QueryLogStatusAwsCleanRoomsServiceMembershipsApiOrStr
    job_log_status: NotRequired[JobLogStatusOrStr]
    default_result_configuration: NotRequired[MembershipProtectedQueryResultConfigurationDict]
    default_job_result_configuration: NotRequired[MembershipProtectedJobResultConfigurationDict]
    payment_configuration: MembershipPaymentConfigurationDict
    is_metrics_enabled: NotRequired[bool]
