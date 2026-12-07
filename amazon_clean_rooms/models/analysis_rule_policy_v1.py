from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_rule_aggregation import AnalysisRuleAggregation, AnalysisRuleAggregationDict
from .analysis_rule_custom import AnalysisRuleCustom, AnalysisRuleCustomDict
from .analysis_rule_id_mapping_table import AnalysisRuleIdMappingTable, AnalysisRuleIdMappingTableDict
from .analysis_rule_list import AnalysisRuleList, AnalysisRuleListDict


class AnalysisRulePolicyV1(SdkBaseModel):
    """Exactly one member is set."""

    list_: Optional[AnalysisRuleList] = Field(default=UNSET, alias="list")
    aggregation: Optional[AnalysisRuleAggregation] = UNSET
    custom: Optional[AnalysisRuleCustom] = UNSET
    id_mapping_table: Optional[AnalysisRuleIdMappingTable] = Field(default=UNSET, alias="idMappingTable")


class AnalysisRulePolicyV1Dict(TypedDict):
    list_: NotRequired[AnalysisRuleListDict]
    aggregation: NotRequired[AnalysisRuleAggregationDict]
    custom: NotRequired[AnalysisRuleCustomDict]
    id_mapping_table: NotRequired[AnalysisRuleIdMappingTableDict]
