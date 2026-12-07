from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ability import AbilityOrStr
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict
from .payment_configuration import PaymentConfiguration, PaymentConfigurationDict


class MemberSummary(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    status: str
    """The status of the member."""

    display_name: str = Field(alias="displayName")
    """The member's display name."""

    abilities: list[AbilityOrStr]
    """The abilities granted to the collaboration member."""

    ml_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="mlAbilities")
    create_time: str = Field(alias="createTime")
    """The time when the member was created."""

    update_time: str = Field(alias="updateTime")
    """The time the member metadata was last updated."""

    membership_id: Optional[str] = Field(default=UNSET, alias="membershipId")
    """The unique ID for the member's associated membership, if present."""

    membership_arn: Optional[str] = Field(default=UNSET, alias="membershipArn")
    """The unique ARN for the member's associated membership, if present."""

    payment_configuration: PaymentConfiguration = Field(alias="paymentConfiguration")


class MemberSummaryDict(TypedDict):
    account_id: str
    status: str
    display_name: str
    abilities: list[AbilityOrStr]
    ml_abilities: NotRequired[MlMemberAbilitiesDict]
    create_time: str
    update_time: str
    membership_id: NotRequired[str]
    membership_arn: NotRequired[str]
    payment_configuration: PaymentConfigurationDict
