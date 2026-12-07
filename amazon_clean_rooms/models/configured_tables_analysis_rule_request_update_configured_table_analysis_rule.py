from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_analysis_rule_policy import (
    ConfiguredTableAnalysisRulePolicy,
    ConfiguredTableAnalysisRulePolicyDict,
)


class ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule(SdkBaseModel):
    analysis_rule_policy: ConfiguredTableAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""


class ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict(TypedDict):
    analysis_rule_policy: ConfiguredTableAnalysisRulePolicyDict
