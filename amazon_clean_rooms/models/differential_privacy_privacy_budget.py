from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .differential_privacy_privacy_budget_aggregation import (
    DifferentialPrivacyPrivacyBudgetAggregation,
    DifferentialPrivacyPrivacyBudgetAggregationDict,
)


class DifferentialPrivacyPrivacyBudget(SdkBaseModel):
    aggregations: list[DifferentialPrivacyPrivacyBudgetAggregation]
    """This information includes the configured epsilon value and the utility in terms of total aggregations, as well as
    the remaining aggregations."""

    epsilon: int
    """The epsilon value that you configured."""


class DifferentialPrivacyPrivacyBudgetDict(TypedDict):
    aggregations: list[DifferentialPrivacyPrivacyBudgetAggregationDict]
    epsilon: int
