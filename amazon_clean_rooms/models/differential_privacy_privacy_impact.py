from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .differential_privacy_preview_aggregation import (
    DifferentialPrivacyPreviewAggregation,
    DifferentialPrivacyPreviewAggregationDict,
)


class DifferentialPrivacyPrivacyImpact(SdkBaseModel):
    aggregations: list[DifferentialPrivacyPreviewAggregation]
    """The number of aggregation functions that you can perform."""


class DifferentialPrivacyPrivacyImpactDict(TypedDict):
    aggregations: list[DifferentialPrivacyPreviewAggregationDict]
