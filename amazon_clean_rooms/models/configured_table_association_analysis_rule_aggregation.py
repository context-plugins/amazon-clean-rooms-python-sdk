from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfiguredTableAssociationAnalysisRuleAggregation(SdkBaseModel):
    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The list of collaboration members who are allowed to receive results of queries run with this configured
    table."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The list of resources or wildcards (ARNs) that are allowed to perform additional analysis on query output. The
    allowedAdditionalAnalyses parameter is currently supported for the list analysis rule (AnalysisRuleList) and the
    custom analysis rule (AnalysisRuleCustom)."""


class ConfiguredTableAssociationAnalysisRuleAggregationDict(TypedDict):
    allowed_result_receivers: NotRequired[list[str]]
    allowed_additional_analyses: NotRequired[list[str]]
