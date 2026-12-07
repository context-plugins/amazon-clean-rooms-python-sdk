from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_analysis_rule import ConfiguredTableAnalysisRule, ConfiguredTableAnalysisRuleDict


class UpdateConfiguredTableAnalysisRuleOutput(SdkBaseModel):
    analysis_rule: ConfiguredTableAnalysisRule = Field(alias="analysisRule")


class UpdateConfiguredTableAnalysisRuleOutputDict(TypedDict):
    analysis_rule: ConfiguredTableAnalysisRuleDict
