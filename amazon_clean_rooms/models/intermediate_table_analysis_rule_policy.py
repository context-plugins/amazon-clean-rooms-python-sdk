from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_analysis_rule_policy_v1 import (
    IntermediateTableAnalysisRulePolicyV1,
    IntermediateTableAnalysisRulePolicyV1Dict,
)


class IntermediateTableAnalysisRulePolicy(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[IntermediateTableAnalysisRulePolicyV1] = UNSET
    """Exactly one member is set."""


class IntermediateTableAnalysisRulePolicyDict(TypedDict):
    v1: NotRequired[IntermediateTableAnalysisRulePolicyV1Dict]
