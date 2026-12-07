from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_threshold import AggregationThreshold, AggregationThresholdDict
from .comparison_controls import ComparisonControls, ComparisonControlsDict
from .differential_privacy_configuration import DifferentialPrivacyConfiguration, DifferentialPrivacyConfigurationDict
from .enums.additional_analyses import AdditionalAnalysesOrStr


class AnalysisRuleCustom(SdkBaseModel):
    allowed_analyses: list[str] = Field(alias="allowedAnalyses")
    """The ARN of the analysis templates that are allowed by the custom analysis rule."""

    allowed_analysis_providers: Optional[list[str]] = Field(default=UNSET, alias="allowedAnalysisProviders")
    """The IDs of the Amazon Web Services accounts that are allowed to query by the custom analysis rule. Required when
    allowedAnalyses is ANY_QUERY."""

    additional_analyses: Optional[AdditionalAnalysesOrStr] = Field(default=UNSET, alias="additionalAnalyses")
    """An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the
    direct query."""

    disallowed_output_columns: Optional[list[str]] = Field(default=UNSET, alias="disallowedOutputColumns")
    """A list of columns that aren't allowed to be shown in the query output."""

    differential_privacy: Optional[DifferentialPrivacyConfiguration] = Field(default=UNSET, alias="differentialPrivacy")
    aggregation_thresholds: Optional[list[AggregationThreshold]] = Field(default=UNSET, alias="aggregationThresholds")
    """The aggregation thresholds that each query output group must satisfy. Clean Rooms filters out any group that
    represents fewer than the specified number of distinct identities. You can specify at most one threshold. You can't
    use aggregation thresholds with differential privacy, or when allowedAnalyses allows only jobs."""

    comparison_controls: Optional[ComparisonControls] = Field(default=UNSET, alias="comparisonControls")
    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The list of Amazon Web Services account IDs that are allowed to receive results from queries run on the
    configured table."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The list of allowed additional analyses for the custom analysis rule."""


class AnalysisRuleCustomDict(TypedDict):
    allowed_analyses: list[str]
    allowed_analysis_providers: NotRequired[list[str]]
    additional_analyses: NotRequired[AdditionalAnalysesOrStr]
    disallowed_output_columns: NotRequired[list[str]]
    differential_privacy: NotRequired[DifferentialPrivacyConfigurationDict]
    aggregation_thresholds: NotRequired[list[AggregationThresholdDict]]
    comparison_controls: NotRequired[ComparisonControlsDict]
    allowed_result_receivers: NotRequired[list[str]]
    allowed_additional_analyses: NotRequired[list[str]]
