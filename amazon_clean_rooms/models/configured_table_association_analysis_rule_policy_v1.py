from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_association_analysis_rule_aggregation import (
    ConfiguredTableAssociationAnalysisRuleAggregation,
    ConfiguredTableAssociationAnalysisRuleAggregationDict,
)
from .configured_table_association_analysis_rule_custom import (
    ConfiguredTableAssociationAnalysisRuleCustom,
    ConfiguredTableAssociationAnalysisRuleCustomDict,
)
from .configured_table_association_analysis_rule_list import (
    ConfiguredTableAssociationAnalysisRuleList,
    ConfiguredTableAssociationAnalysisRuleListDict,
)


class ConfiguredTableAssociationAnalysisRulePolicyV1(SdkBaseModel):
    """Exactly one member is set."""

    list_: Optional[ConfiguredTableAssociationAnalysisRuleList] = Field(default=UNSET, alias="list")
    aggregation: Optional[ConfiguredTableAssociationAnalysisRuleAggregation] = UNSET
    custom: Optional[ConfiguredTableAssociationAnalysisRuleCustom] = UNSET


class ConfiguredTableAssociationAnalysisRulePolicyV1Dict(TypedDict):
    list_: NotRequired[ConfiguredTableAssociationAnalysisRuleListDict]
    aggregation: NotRequired[ConfiguredTableAssociationAnalysisRuleAggregationDict]
    custom: NotRequired[ConfiguredTableAssociationAnalysisRuleCustomDict]
