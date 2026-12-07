from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.custom_ml_member_ability import CustomMlMemberAbilityOrStr


class MlMemberAbilities(SdkBaseModel):
    custom_ml_member_abilities: list[CustomMlMemberAbilityOrStr] = Field(alias="customMLMemberAbilities")
    """The custom ML member abilities for a collaboration member."""


class MlMemberAbilitiesDict(TypedDict):
    custom_ml_member_abilities: list[CustomMlMemberAbilityOrStr]
