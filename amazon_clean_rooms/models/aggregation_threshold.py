from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_aggregate_expression_type import AllowedAggregateExpressionTypeOrStr
from .output_column_threshold import OutputColumnThreshold, OutputColumnThresholdDict


class AggregationThreshold(SdkBaseModel):
    identity_columns: list[str] = Field(alias="identityColumns")
    """The identity column, such as user_id, whose distinct values Clean Rooms counts to enforce minimum aggregation
    thresholds. Currently, you can specify only one column, and its data type must be string, varchar, or char."""

    minimum_identity_count: int = Field(alias="minimumIdentityCount")
    """The minimum number of distinct identities that each query output group must represent. This threshold applies to
    all output columns in the table. To override this threshold for a specific column, use outputColumnThresholds."""

    type_: Literal["COUNT_DISTINCT"] = Field(default="COUNT_DISTINCT", alias="type")
    """The type of aggregation that the threshold enforces. Currently, the only supported value is COUNT_DISTINCT, which
    counts the distinct values in the identity column."""

    output_column_thresholds: Optional[list[OutputColumnThreshold]] = Field(
        default=UNSET, alias="outputColumnThresholds"
    )
    """The per-column overrides of minimumIdentityCount. An output column without an override uses
    minimumIdentityCount."""

    allowed_aggregate_expression_type: AllowedAggregateExpressionTypeOrStr = Field(
        alias="allowedAggregateExpressionType"
    )
    """Specifies whether a query can aggregate a transformed column. This applies to the arguments of both aggregate and
    window functions. Valid values are: COLUMNS_ONLY – A query can aggregate only a direct column reference, such as
    SUM(amount), or a constant. Clean Rooms rejects a query that transforms a column and then aggregates it, such as
    SUM(amount * 2) or SUM(ROUND(amount)). ANY_EXPRESSION – A query can aggregate any expression. This includes
    arithmetic, such as SUM(price * quantity); a cast, such as SUM(CAST(amount AS DECIMAL)); a nested function call,
    such as SUM(COALESCE(amount, 0)); and a"""


class AggregationThresholdDict(TypedDict):
    identity_columns: list[str]
    minimum_identity_count: int
    type_: Literal["COUNT_DISTINCT"]
    output_column_thresholds: NotRequired[list[OutputColumnThresholdDict]]
    allowed_aggregate_expression_type: AllowedAggregateExpressionTypeOrStr
