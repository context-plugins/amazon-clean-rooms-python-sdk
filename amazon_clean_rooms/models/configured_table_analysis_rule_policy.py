from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_analysis_rule_policy_v1 import (
    ConfiguredTableAnalysisRulePolicyV1,
    ConfiguredTableAnalysisRulePolicyV1Dict,
)


class ConfiguredTableAnalysisRulePolicy(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[ConfiguredTableAnalysisRulePolicyV1] = UNSET
    """Exactly one member is set."""


class ConfiguredTableAnalysisRulePolicyDict(TypedDict):
    v1: NotRequired[ConfiguredTableAnalysisRulePolicyV1Dict]
