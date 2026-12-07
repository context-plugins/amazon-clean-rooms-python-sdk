from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DifferentialPrivacyTemplateUpdateParameters(SdkBaseModel):
    epsilon: Optional[int] = UNSET
    """The updated epsilon value that you want to use."""

    users_noise_per_query: Optional[int] = Field(default=UNSET, alias="usersNoisePerQuery")
    """The updated value of noise added per query. It is measured in terms of the number of users whose contributions
    you want to obscure. This value governs the rate at which the privacy budget is depleted."""


class DifferentialPrivacyTemplateUpdateParametersDict(TypedDict):
    epsilon: NotRequired[int]
    users_noise_per_query: NotRequired[int]
