from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table_analysis_rule_policy import (
    IntermediateTableAnalysisRulePolicy,
    IntermediateTableAnalysisRulePolicyDict,
)


class MembershipsIntermediateTablesAnalysisRuleRequest(SdkBaseModel):
    analysis_rule_type: Literal["CUSTOM"] = Field(default="CUSTOM", alias="analysisRuleType")
    """The type of analysis rule to create. Currently, only CUSTOM is supported."""

    analysis_rule_policy: IntermediateTableAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""


class MembershipsIntermediateTablesAnalysisRuleRequestDict(TypedDict):
    analysis_rule_type: Literal["CUSTOM"]
    analysis_rule_policy: IntermediateTableAnalysisRulePolicyDict
