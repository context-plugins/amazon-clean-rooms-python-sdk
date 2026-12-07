from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .privacy_impact import PrivacyImpact, PrivacyImpactDict


class PreviewPrivacyImpactOutput(SdkBaseModel):
    privacy_impact: PrivacyImpact = Field(alias="privacyImpact")
    """Exactly one member is set."""


class PreviewPrivacyImpactOutputDict(TypedDict):
    privacy_impact: PrivacyImpactDict
