from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_association_analysis_rule_policy import (
    ConfiguredTableAssociationAnalysisRulePolicy,
    ConfiguredTableAssociationAnalysisRulePolicyDict,
)
from .enums.type_configured_table_association_analysis_rule import TypeConfiguredTableAssociationAnalysisRuleOrStr


class ConfiguredTableAssociationAnalysisRule(SdkBaseModel):
    membership_identifier: str = Field(alias="membershipIdentifier")
    """The membership identifier for the configured table association analysis rule."""

    configured_table_association_id: str = Field(alias="configuredTableAssociationId")
    """The unique identifier for the configured table association."""

    configured_table_association_arn: str = Field(alias="configuredTableAssociationArn")
    """The Amazon Resource Name (ARN) of the configured table association."""

    policy: ConfiguredTableAssociationAnalysisRulePolicy
    """Exactly one member is set."""

    type_: TypeConfiguredTableAssociationAnalysisRuleOrStr = Field(alias="type")
    """The type of the configured table association analysis rule."""

    create_time: str = Field(alias="createTime")
    """The creation time of the configured table association analysis rule."""

    update_time: str = Field(alias="updateTime")
    """The update time of the configured table association analysis rule."""


class ConfiguredTableAssociationAnalysisRuleDict(TypedDict):
    membership_identifier: str
    configured_table_association_id: str
    configured_table_association_arn: str
    policy: ConfiguredTableAssociationAnalysisRulePolicyDict
    type_: TypeConfiguredTableAssociationAnalysisRuleOrStr
    create_time: str
    update_time: str
