from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_rule import AnalysisRule, AnalysisRuleDict


class GetSchemaAnalysisRuleOutput(SdkBaseModel):
    analysis_rule: AnalysisRule = Field(alias="analysisRule")


class GetSchemaAnalysisRuleOutputDict(TypedDict):
    analysis_rule: AnalysisRuleDict
