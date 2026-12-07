from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .preview_privacy_impact_parameters_input import (
    PreviewPrivacyImpactParametersInput,
    PreviewPrivacyImpactParametersInputDict,
)


class MembershipsPreviewprivacyimpactRequest(SdkBaseModel):
    parameters: PreviewPrivacyImpactParametersInput
    """Exactly one member is set."""


class MembershipsPreviewprivacyimpactRequestDict(TypedDict):
    parameters: PreviewPrivacyImpactParametersInputDict
