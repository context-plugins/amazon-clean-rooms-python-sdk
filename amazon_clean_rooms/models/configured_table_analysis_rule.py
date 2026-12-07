from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_analysis_rule_policy import (
    ConfiguredTableAnalysisRulePolicy,
    ConfiguredTableAnalysisRulePolicyDict,
)
from .enums.type_configured_table_analysis_rule import TypeConfiguredTableAnalysisRuleOrStr


class ConfiguredTableAnalysisRule(SdkBaseModel):
    configured_table_id: str = Field(alias="configuredTableId")
    """The unique ID for the configured table."""

    configured_table_arn: str = Field(alias="configuredTableArn")
    """The unique ARN for the configured table."""

    policy: ConfiguredTableAnalysisRulePolicy
    """Exactly one member is set."""

    type_: TypeConfiguredTableAnalysisRuleOrStr = Field(alias="type")
    """The type of configured table analysis rule."""

    create_time: str = Field(alias="createTime")
    """The time the configured table analysis rule was created."""

    update_time: str = Field(alias="updateTime")
    """The time the configured table analysis rule was last updated."""


class ConfiguredTableAnalysisRuleDict(TypedDict):
    configured_table_id: str
    configured_table_arn: str
    policy: ConfiguredTableAnalysisRulePolicyDict
    type_: TypeConfiguredTableAnalysisRuleOrStr
    create_time: str
    update_time: str
