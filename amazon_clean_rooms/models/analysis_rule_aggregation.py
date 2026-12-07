from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_column import AggregateColumn, AggregateColumnDict
from .aggregation_constraint import AggregationConstraint, AggregationConstraintDict
from .enums.additional_analyses_analysis_rule_aggregation import AdditionalAnalysesAnalysisRuleAggregationOrStr


class AnalysisRuleAggregation(SdkBaseModel):
    aggregate_columns: list[AggregateColumn] = Field(alias="aggregateColumns")
    """The columns that query runners are allowed to use in aggregation queries."""

    join_columns: list[str] = Field(alias="joinColumns")
    """Columns in configured table that can be used in join statements and/or as aggregate columns. They can never be
    outputted directly."""

    join_required: Optional[str] = Field(default=UNSET, alias="joinRequired")
    """Control that requires member who runs query to do a join with their configured table and/or other configured
    table in query."""

    allowed_join_operators: Optional[list[str]] = Field(default=UNSET, alias="allowedJoinOperators")
    """Which logical operators (if any) are to be used in an INNER JOIN match condition. Default is AND."""

    dimension_columns: list[str] = Field(alias="dimensionColumns")
    """The columns that query runners are allowed to select, group by, or filter by."""

    scalar_functions: list[str] = Field(alias="scalarFunctions")
    """Set of scalar functions that are allowed to be used on dimension columns and the output of aggregation of
    metrics."""

    output_constraints: list[AggregationConstraint] = Field(alias="outputConstraints")
    """Columns that must meet a specific threshold value (after an aggregation function is applied to it) for each
    output row to be returned."""

    additional_analyses: Optional[AdditionalAnalysesAnalysisRuleAggregationOrStr] = Field(
        default=UNSET, alias="additionalAnalyses"
    )
    """An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the
    direct query. The additionalAnalyses parameter is currently supported for the list analysis rule (AnalysisRuleList)
    and the custom analysis rule (AnalysisRuleCustom)."""


class AnalysisRuleAggregationDict(TypedDict):
    aggregate_columns: list[AggregateColumnDict]
    join_columns: list[str]
    join_required: NotRequired[str]
    allowed_join_operators: NotRequired[list[str]]
    dimension_columns: list[str]
    scalar_functions: list[str]
    output_constraints: list[AggregationConstraintDict]
    additional_analyses: NotRequired[AdditionalAnalysesAnalysisRuleAggregationOrStr]
