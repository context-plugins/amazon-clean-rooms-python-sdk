from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ml_synthetic_data_parameters import MlSyntheticDataParameters, MlSyntheticDataParametersDict


class SyntheticDataParameters(SdkBaseModel):
    """Exactly one member is set."""

    ml_synthetic_data_parameters: Optional[MlSyntheticDataParameters] = Field(
        default=UNSET, alias="mlSyntheticDataParameters"
    )


class SyntheticDataParametersDict(TypedDict):
    ml_synthetic_data_parameters: NotRequired[MlSyntheticDataParametersDict]
