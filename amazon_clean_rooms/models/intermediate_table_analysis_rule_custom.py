from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_threshold import AggregationThreshold, AggregationThresholdDict
from .comparison_controls import ComparisonControls, ComparisonControlsDict
from .differential_privacy_configuration import DifferentialPrivacyConfiguration, DifferentialPrivacyConfigurationDict
from .enums.additional_analyses_intermediate_table_analysis_rule_custom import (
    AdditionalAnalysesIntermediateTableAnalysisRuleCustomOrStr,
)


class IntermediateTableAnalysisRuleCustom(SdkBaseModel):
    allowed_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAnalyses")
    """The list of allowed analyses that can be performed on the intermediate table."""

    additional_analyses: Optional[AdditionalAnalysesIntermediateTableAnalysisRuleCustomOrStr] = Field(
        default=UNSET, alias="additionalAnalyses"
    )
    """The setting that controls whether additional analyses are allowed on the intermediate table."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The list of allowed additional analyses for the intermediate table."""

    allowed_analysis_providers: Optional[list[str]] = Field(default=UNSET, alias="allowedAnalysisProviders")
    """The list of Amazon Web Services account IDs for the allowed analysis providers."""

    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The list of Amazon Web Services account IDs that are allowed to receive results from queries run on the
    intermediate table."""

    differential_privacy: Optional[DifferentialPrivacyConfiguration] = Field(default=UNSET, alias="differentialPrivacy")
    disallowed_output_columns: Optional[list[str]] = Field(default=UNSET, alias="disallowedOutputColumns")
    """The list of columns that are not allowed in the query output."""

    aggregation_thresholds: Optional[list[AggregationThreshold]] = Field(default=UNSET, alias="aggregationThresholds")
    """The aggregation thresholds that each query output group must satisfy. Clean Rooms filters out any group that
    represents fewer than the specified number of distinct identities. You can specify at most one threshold. You can't
    use aggregation thresholds with differential privacy, or when allowedAnalyses allows only jobs."""

    comparison_controls: Optional[ComparisonControls] = Field(default=UNSET, alias="comparisonControls")


class IntermediateTableAnalysisRuleCustomDict(TypedDict):
    allowed_analyses: NotRequired[list[str]]
    additional_analyses: NotRequired[AdditionalAnalysesIntermediateTableAnalysisRuleCustomOrStr]
    allowed_additional_analyses: NotRequired[list[str]]
    allowed_analysis_providers: NotRequired[list[str]]
    allowed_result_receivers: NotRequired[list[str]]
    differential_privacy: NotRequired[DifferentialPrivacyConfigurationDict]
    disallowed_output_columns: NotRequired[list[str]]
    aggregation_thresholds: NotRequired[list[AggregationThresholdDict]]
    comparison_controls: NotRequired[ComparisonControlsDict]
