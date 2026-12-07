from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_association_analysis_rule import (
    ConfiguredTableAssociationAnalysisRule,
    ConfiguredTableAssociationAnalysisRuleDict,
)


class CreateConfiguredTableAssociationAnalysisRuleOutput(SdkBaseModel):
    analysis_rule: ConfiguredTableAssociationAnalysisRule = Field(alias="analysisRule")


class CreateConfiguredTableAssociationAnalysisRuleOutputDict(TypedDict):
    analysis_rule: ConfiguredTableAssociationAnalysisRuleDict
