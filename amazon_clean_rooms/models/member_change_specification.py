from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_ability import MemberAbilityOrStr
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict
from .payment_configuration import PaymentConfiguration, PaymentConfigurationDict


class MemberChangeSpecification(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the member to add to the collaboration."""

    member_abilities: list[MemberAbilityOrStr] = Field(alias="memberAbilities")
    """The abilities granted to the collaboration member. These determine what actions the member can perform within the
    collaboration. The following values are currently not supported: CAN_QUERY and CAN_RUN_JOB. Set the value of
    memberAbilities to [] to allow a member to contribute data. Set the value of memberAbilities to
    [CAN_RECEIVE_RESULTS] to allow a member to contribute data and receive results. Set the value of memberAbilities to
    [CAN_EXPORT_QUERY_ANALYSIS_LOG] so that the member can export the analysis logs for a protected query. Having this
    ability isn't sufficient on its own: You can expor"""

    ml_member_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="mlMemberAbilities")
    payment_configuration: Optional[PaymentConfiguration] = Field(default=UNSET, alias="paymentConfiguration")
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Specifies the display name that will be shown for this member in the collaboration. While this field is required
    when inviting new members, it becomes optional when modifying abilities of existing collaboration members."""


class MemberChangeSpecificationDict(TypedDict):
    account_id: str
    member_abilities: list[MemberAbilityOrStr]
    ml_member_abilities: NotRequired[MlMemberAbilitiesDict]
    payment_configuration: NotRequired[PaymentConfigurationDict]
    display_name: NotRequired[str]
