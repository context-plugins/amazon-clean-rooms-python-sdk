from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComparisonControls(SdkBaseModel):
    allowed_literal_comparison_columns: list[str] = Field(alias="allowedLiteralComparisonColumns")
    """The columns that a query can compare to literal values, for example, in a WHERE clause. Clean Rooms rejects a
    query that compares any other column to a literal value. Specify an empty list to block literal comparison on every
    column. You can't specify a column that you also use as an identity column in an aggregation threshold."""

    allowed_column_comparison_columns: list[str] = Field(alias="allowedColumnComparisonColumns")
    """The columns that a query can compare to another column, for example, in a join, a WHERE clause, a GROUP BY
    clause, or a window function. Clean Rooms rejects a query that uses any other column in a column-to-column
    comparison. Specify an empty list to block column-to-column comparison on every column."""


class ComparisonControlsDict(TypedDict):
    allowed_literal_comparison_columns: list[str]
    allowed_column_comparison_columns: list[str]
