from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_column import AggregateColumn, AggregateColumnDict
from .aggregation_constraint import AggregationConstraint, AggregationConstraintDict
from .enums.additional_analyses_consolidated_policy_aggregation import (
    AdditionalAnalysesConsolidatedPolicyAggregationOrStr,
)


class ConsolidatedPolicyAggregation(SdkBaseModel):
    aggregate_columns: list[AggregateColumn] = Field(alias="aggregateColumns")
    """Aggregate columns in consolidated policy aggregation."""

    join_columns: list[str] = Field(alias="joinColumns")
    """The columns to join on."""

    join_required: Optional[str] = Field(default=UNSET, alias="joinRequired")
    """Join required"""

    allowed_join_operators: Optional[list[str]] = Field(default=UNSET, alias="allowedJoinOperators")
    """The allowed join operators."""

    dimension_columns: list[str] = Field(alias="dimensionColumns")
    """The dimension columns of the consolidated policy aggregation."""

    scalar_functions: list[str] = Field(alias="scalarFunctions")
    """The scalar functions."""

    output_constraints: list[AggregationConstraint] = Field(alias="outputConstraints")
    """The output constraints of the consolidated policy aggregation."""

    additional_analyses: Optional[AdditionalAnalysesConsolidatedPolicyAggregationOrStr] = Field(
        default=UNSET, alias="additionalAnalyses"
    )
    """Additional analyses for the consolidated policy aggregation."""

    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The allowed result receivers."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The additional analyses allowed by the consolidated policy aggregation."""


class ConsolidatedPolicyAggregationDict(TypedDict):
    aggregate_columns: list[AggregateColumnDict]
    join_columns: list[str]
    join_required: NotRequired[str]
    allowed_join_operators: NotRequired[list[str]]
    dimension_columns: list[str]
    scalar_functions: list[str]
    output_constraints: list[AggregationConstraintDict]
    additional_analyses: NotRequired[AdditionalAnalysesConsolidatedPolicyAggregationOrStr]
    allowed_result_receivers: NotRequired[list[str]]
    allowed_additional_analyses: NotRequired[list[str]]
