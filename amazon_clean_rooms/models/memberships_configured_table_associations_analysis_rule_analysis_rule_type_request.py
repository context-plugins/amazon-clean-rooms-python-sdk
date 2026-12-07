from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_association_analysis_rule_policy import (
    ConfiguredTableAssociationAnalysisRulePolicy,
    ConfiguredTableAssociationAnalysisRulePolicyDict,
)


class MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest(SdkBaseModel):
    analysis_rule_policy: ConfiguredTableAssociationAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""


class MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict(TypedDict):
    analysis_rule_policy: ConfiguredTableAssociationAnalysisRulePolicyDict
