from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_differential_privacy_preview_aggregation import TypeDifferentialPrivacyPreviewAggregationOrStr


class DifferentialPrivacyPreviewAggregation(SdkBaseModel):
    type_: TypeDifferentialPrivacyPreviewAggregationOrStr = Field(alias="type")
    """The type of aggregation function."""

    max_count: int = Field(alias="maxCount")
    """The maximum number of aggregations that the member who can query can run given the epsilon and noise
    parameters."""


class DifferentialPrivacyPreviewAggregationDict(TypedDict):
    type_: TypeDifferentialPrivacyPreviewAggregationOrStr
    max_count: int
