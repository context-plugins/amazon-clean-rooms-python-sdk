from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_type import AggregationTypeOrStr


class DifferentialPrivacySensitivityParameters(SdkBaseModel):
    aggregation_type: AggregationTypeOrStr = Field(alias="aggregationType")
    """The type of aggregation function that was run."""

    aggregation_expression: str = Field(alias="aggregationExpression")
    """The aggregation expression that was run."""

    user_contribution_limit: int = Field(alias="userContributionLimit")
    """The maximum number of rows contributed by a user in a SQL query."""

    min_column_value: Optional[float] = Field(default=UNSET, alias="minColumnValue")
    """The lower bound of the aggregation expression."""

    max_column_value: Optional[float] = Field(default=UNSET, alias="maxColumnValue")
    """The upper bound of the aggregation expression."""


class DifferentialPrivacySensitivityParametersDict(TypedDict):
    aggregation_type: AggregationTypeOrStr
    aggregation_expression: str
    user_contribution_limit: int
    min_column_value: NotRequired[float]
    max_column_value: NotRequired[float]
