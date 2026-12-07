from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table_analysis_rule_policy import (
    IntermediateTableAnalysisRulePolicy,
    IntermediateTableAnalysisRulePolicyDict,
)


class MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest(SdkBaseModel):
    analysis_rule_policy: IntermediateTableAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""


class MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict(TypedDict):
    analysis_rule_policy: IntermediateTableAnalysisRulePolicyDict
