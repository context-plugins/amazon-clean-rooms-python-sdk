from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_analysis_rule_custom import (
    IntermediateTableAnalysisRuleCustom,
    IntermediateTableAnalysisRuleCustomDict,
)


class IntermediateTableAnalysisRulePolicyV1(SdkBaseModel):
    """Exactly one member is set."""

    custom: Optional[IntermediateTableAnalysisRuleCustom] = UNSET


class IntermediateTableAnalysisRulePolicyV1Dict(TypedDict):
    custom: NotRequired[IntermediateTableAnalysisRuleCustomDict]
