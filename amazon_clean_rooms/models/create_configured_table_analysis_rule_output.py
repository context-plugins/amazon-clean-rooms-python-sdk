from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_analysis_rule import ConfiguredTableAnalysisRule, ConfiguredTableAnalysisRuleDict


class CreateConfiguredTableAnalysisRuleOutput(SdkBaseModel):
    analysis_rule: ConfiguredTableAnalysisRule = Field(alias="analysisRule")


class CreateConfiguredTableAnalysisRuleOutputDict(TypedDict):
    analysis_rule: ConfiguredTableAnalysisRuleDict
