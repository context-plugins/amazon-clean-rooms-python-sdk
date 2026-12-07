from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_association_analysis_rule_policy import (
    ConfiguredTableAssociationAnalysisRulePolicy,
    ConfiguredTableAssociationAnalysisRulePolicyDict,
)
from .enums.analysis_rule_type import AnalysisRuleTypeOrStr


class MembershipsConfiguredTableAssociationsAnalysisRuleRequest(SdkBaseModel):
    analysis_rule_type: AnalysisRuleTypeOrStr = Field(alias="analysisRuleType")
    """The type of analysis rule."""

    analysis_rule_policy: ConfiguredTableAssociationAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""


class MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict(TypedDict):
    analysis_rule_type: AnalysisRuleTypeOrStr
    analysis_rule_policy: ConfiguredTableAssociationAnalysisRulePolicyDict
