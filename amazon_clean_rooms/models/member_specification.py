from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_ability import MemberAbilityOrStr
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict
from .payment_configuration import PaymentConfiguration, PaymentConfigurationDict


class MemberSpecification(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    member_abilities: list[MemberAbilityOrStr] = Field(alias="memberAbilities")
    """The abilities granted to the collaboration member."""

    ml_member_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="mlMemberAbilities")
    display_name: str = Field(alias="displayName")
    """The member's display name."""

    payment_configuration: Optional[PaymentConfiguration] = Field(default=UNSET, alias="paymentConfiguration")


class MemberSpecificationDict(TypedDict):
    account_id: str
    member_abilities: list[MemberAbilityOrStr]
    ml_member_abilities: NotRequired[MlMemberAbilitiesDict]
    display_name: str
    payment_configuration: NotRequired[PaymentConfigurationDict]
