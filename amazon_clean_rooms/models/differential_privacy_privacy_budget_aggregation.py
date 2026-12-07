from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_differential_privacy_privacy_budget_aggregation import (
    TypeDifferentialPrivacyPrivacyBudgetAggregationOrStr,
)


class DifferentialPrivacyPrivacyBudgetAggregation(SdkBaseModel):
    type_: TypeDifferentialPrivacyPrivacyBudgetAggregationOrStr = Field(alias="type")
    """The different types of aggregation functions that you can perform."""

    max_count: int = Field(alias="maxCount")
    """The maximum number of aggregation functions that you can perform with the given privacy budget."""

    remaining_count: int = Field(alias="remainingCount")
    """The remaining number of aggregation functions that can be run with the available privacy budget."""


class DifferentialPrivacyPrivacyBudgetAggregationDict(TypedDict):
    type_: TypeDifferentialPrivacyPrivacyBudgetAggregationOrStr
    max_count: int
    remaining_count: int
