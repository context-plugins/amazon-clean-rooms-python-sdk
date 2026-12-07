from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_constraint import QueryConstraint, QueryConstraintDict


class AnalysisRuleIdMappingTable(SdkBaseModel):
    join_columns: list[str] = Field(alias="joinColumns")
    """The columns that query runners are allowed to use in an INNER JOIN statement."""

    query_constraints: list[QueryConstraint] = Field(alias="queryConstraints")
    """The query constraints of the analysis rule ID mapping table."""

    dimension_columns: Optional[list[str]] = Field(default=UNSET, alias="dimensionColumns")
    """The columns that query runners are allowed to select, group by, or filter by."""


class AnalysisRuleIdMappingTableDict(TypedDict):
    join_columns: list[str]
    query_constraints: list[QueryConstraintDict]
    dimension_columns: NotRequired[list[str]]
