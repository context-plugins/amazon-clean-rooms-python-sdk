from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .differential_privacy_sensitivity_parameters import (
    DifferentialPrivacySensitivityParameters,
    DifferentialPrivacySensitivityParametersDict,
)


class DifferentialPrivacyParameters(SdkBaseModel):
    sensitivity_parameters: list[DifferentialPrivacySensitivityParameters] = Field(alias="sensitivityParameters")
    """Provides the sensitivity parameters that you can use to better understand the total amount of noise in query
    results."""


class DifferentialPrivacyParametersDict(TypedDict):
    sensitivity_parameters: list[DifferentialPrivacySensitivityParametersDict]
