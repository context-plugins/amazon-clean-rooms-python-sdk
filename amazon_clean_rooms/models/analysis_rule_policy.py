from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_rule_policy_v1 import AnalysisRulePolicyV1, AnalysisRulePolicyV1Dict


class AnalysisRulePolicy(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[AnalysisRulePolicyV1] = UNSET
    """Exactly one member is set."""


class AnalysisRulePolicyDict(TypedDict):
    v1: NotRequired[AnalysisRulePolicyV1Dict]
