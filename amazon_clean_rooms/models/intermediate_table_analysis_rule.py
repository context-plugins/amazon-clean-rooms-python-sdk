from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table_analysis_rule_policy import (
    IntermediateTableAnalysisRulePolicy,
    IntermediateTableAnalysisRulePolicyDict,
)


class IntermediateTableAnalysisRule(SdkBaseModel):
    intermediate_table_identifier: str = Field(alias="intermediateTableIdentifier")
    """The unique identifier of the intermediate table associated with this analysis rule."""

    intermediate_table_arn: str = Field(alias="intermediateTableArn")
    """The Amazon Resource Name (ARN) of the intermediate table associated with this analysis rule."""

    analysis_rule_policy: IntermediateTableAnalysisRulePolicy = Field(alias="analysisRulePolicy")
    """Exactly one member is set."""

    analysis_rule_type: Literal["CUSTOM"] = Field(default="CUSTOM", alias="analysisRuleType")
    """The type of the analysis rule."""

    create_time: str = Field(alias="createTime")
    """The time the analysis rule was created."""

    update_time: str = Field(alias="updateTime")
    """The time the analysis rule was last updated."""


class IntermediateTableAnalysisRuleDict(TypedDict):
    intermediate_table_identifier: str
    intermediate_table_arn: str
    analysis_rule_policy: IntermediateTableAnalysisRulePolicyDict
    analysis_rule_type: Literal["CUSTOM"]
    create_time: str
    update_time: str
