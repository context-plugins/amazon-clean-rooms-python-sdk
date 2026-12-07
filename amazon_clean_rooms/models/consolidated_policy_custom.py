from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_threshold import AggregationThreshold, AggregationThresholdDict
from .comparison_controls import ComparisonControls, ComparisonControlsDict
from .differential_privacy_configuration import DifferentialPrivacyConfiguration, DifferentialPrivacyConfigurationDict
from .enums.additional_analyses_consolidated_policy_custom import AdditionalAnalysesConsolidatedPolicyCustomOrStr


class ConsolidatedPolicyCustom(SdkBaseModel):
    allowed_analyses: list[str] = Field(alias="allowedAnalyses")
    """The allowed analyses."""

    allowed_analysis_providers: Optional[list[str]] = Field(default=UNSET, alias="allowedAnalysisProviders")
    """The allowed analysis providers."""

    additional_analyses: Optional[AdditionalAnalysesConsolidatedPolicyCustomOrStr] = Field(
        default=UNSET, alias="additionalAnalyses"
    )
    """Additional analyses for the consolidated policy."""

    disallowed_output_columns: Optional[list[str]] = Field(default=UNSET, alias="disallowedOutputColumns")
    """Disallowed output columns"""

    differential_privacy: Optional[DifferentialPrivacyConfiguration] = Field(default=UNSET, alias="differentialPrivacy")
    aggregation_thresholds: Optional[list[AggregationThreshold]] = Field(default=UNSET, alias="aggregationThresholds")
    """The aggregation thresholds for the consolidated policy."""

    comparison_controls: Optional[ComparisonControls] = Field(default=UNSET, alias="comparisonControls")
    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The allowed result receivers."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The additional analyses allowed by the consolidated policy."""


class ConsolidatedPolicyCustomDict(TypedDict):
    allowed_analyses: list[str]
    allowed_analysis_providers: NotRequired[list[str]]
    additional_analyses: NotRequired[AdditionalAnalysesConsolidatedPolicyCustomOrStr]
    disallowed_output_columns: NotRequired[list[str]]
    differential_privacy: NotRequired[DifferentialPrivacyConfigurationDict]
    aggregation_thresholds: NotRequired[list[AggregationThresholdDict]]
    comparison_controls: NotRequired[ComparisonControlsDict]
    allowed_result_receivers: NotRequired[list[str]]
    allowed_additional_analyses: NotRequired[list[str]]
