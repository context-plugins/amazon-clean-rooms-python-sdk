from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AggregateColumn(SdkBaseModel):
    column_names: list[str] = Field(alias="columnNames")
    """Column names in configured table of aggregate columns."""

    function: str
    """Aggregation function that can be applied to aggregate column in query."""


class AggregateColumnDict(TypedDict):
    column_names: list[str]
    function: str
