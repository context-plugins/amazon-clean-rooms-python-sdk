from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table_analysis_rule import IntermediateTableAnalysisRule, IntermediateTableAnalysisRuleDict


class GetIntermediateTableAnalysisRuleOutput(SdkBaseModel):
    analysis_rule: IntermediateTableAnalysisRule = Field(alias="analysisRule")


class GetIntermediateTableAnalysisRuleOutputDict(TypedDict):
    analysis_rule: IntermediateTableAnalysisRuleDict
