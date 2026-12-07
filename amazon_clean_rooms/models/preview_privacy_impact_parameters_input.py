from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .differential_privacy_preview_parameters_input import (
    DifferentialPrivacyPreviewParametersInput,
    DifferentialPrivacyPreviewParametersInputDict,
)


class PreviewPrivacyImpactParametersInput(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyPreviewParametersInput] = Field(
        default=UNSET, alias="differentialPrivacy"
    )


class PreviewPrivacyImpactParametersInputDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyPreviewParametersInputDict]
