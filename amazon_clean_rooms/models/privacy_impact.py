from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .differential_privacy_privacy_impact import DifferentialPrivacyPrivacyImpact, DifferentialPrivacyPrivacyImpactDict


class PrivacyImpact(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyPrivacyImpact] = Field(default=UNSET, alias="differentialPrivacy")


class PrivacyImpactDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyPrivacyImpactDict]
