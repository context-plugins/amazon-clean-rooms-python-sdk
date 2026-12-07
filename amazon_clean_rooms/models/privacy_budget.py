from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_budget import AccessBudget, AccessBudgetDict
from .differential_privacy_privacy_budget import DifferentialPrivacyPrivacyBudget, DifferentialPrivacyPrivacyBudgetDict


class PrivacyBudget(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyPrivacyBudget] = Field(default=UNSET, alias="differentialPrivacy")
    access_budget: Optional[AccessBudget] = Field(default=UNSET, alias="accessBudget")


class PrivacyBudgetDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyPrivacyBudgetDict]
    access_budget: NotRequired[AccessBudgetDict]
