from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AggregationConstraint(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """Column in aggregation constraint for which there must be a minimum number of distinct values in an output row for
    it to be in the query output."""

    minimum: int
    """The minimum number of distinct values that an output row must be an aggregation of. Minimum threshold of distinct
    values for a specified column that must exist in an output row for it to be in the query output."""

    type_: str = Field(alias="type")
    """The type of aggregation the constraint allows. The only valid value is currently ``COUNT_DISTINCT``."""


class AggregationConstraintDict(TypedDict):
    column_name: str
    minimum: int
    type_: str
