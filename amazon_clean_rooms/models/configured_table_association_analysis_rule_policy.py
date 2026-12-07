from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_association_analysis_rule_policy_v1 import (
    ConfiguredTableAssociationAnalysisRulePolicyV1,
    ConfiguredTableAssociationAnalysisRulePolicyV1Dict,
)


class ConfiguredTableAssociationAnalysisRulePolicy(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[ConfiguredTableAssociationAnalysisRulePolicyV1] = UNSET
    """Exactly one member is set."""


class ConfiguredTableAssociationAnalysisRulePolicyDict(TypedDict):
    v1: NotRequired[ConfiguredTableAssociationAnalysisRulePolicyV1Dict]
