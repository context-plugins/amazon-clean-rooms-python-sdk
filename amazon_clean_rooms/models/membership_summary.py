from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_ability import MemberAbilityOrStr
from .membership_payment_configuration import MembershipPaymentConfiguration, MembershipPaymentConfigurationDict
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict


class MembershipSummary(SdkBaseModel):
    id: str
    """The unique ID for the membership's collaboration."""

    arn: str
    """The unique ARN for the membership."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the membership's associated collaboration."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the membership's collaboration."""

    collaboration_creator_account_id: str = Field(alias="collaborationCreatorAccountId")
    """The identifier of the Amazon Web Services principal that created the collaboration. Currently only supports
    Amazon Web Services account ID."""

    collaboration_creator_display_name: str = Field(alias="collaborationCreatorDisplayName")
    """The display name of the collaboration creator."""

    collaboration_name: str = Field(alias="collaborationName")
    """The name for the membership's collaboration."""

    create_time: str = Field(alias="createTime")
    """The time when the membership was created."""

    update_time: str = Field(alias="updateTime")
    """The time the membership metadata was last updated."""

    status: str
    """The status of the membership."""

    member_abilities: list[MemberAbilityOrStr] = Field(alias="memberAbilities")
    """The abilities granted to the collaboration member."""

    ml_member_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="mlMemberAbilities")
    payment_configuration: MembershipPaymentConfiguration = Field(alias="paymentConfiguration")


class MembershipSummaryDict(TypedDict):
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
    payment_configuration: MembershipPaymentConfigurationDict
