from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DifferentialPrivacyPreviewParametersInput(SdkBaseModel):
    epsilon: int
    """The epsilon value that you want to preview."""

    users_noise_per_query: int = Field(alias="usersNoisePerQuery")
    """Noise added per query is measured in terms of the number of users whose contributions you want to obscure. This
    value governs the rate at which the privacy budget is depleted."""


class DifferentialPrivacyPreviewParametersInputDict(TypedDict):
    epsilon: int
    users_noise_per_query: int
