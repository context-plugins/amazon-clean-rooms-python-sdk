from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_rule_policy import AnalysisRulePolicy, AnalysisRulePolicyDict
from .configured_table_association_analysis_rule_policy import (
    ConfiguredTableAssociationAnalysisRulePolicy,
    ConfiguredTableAssociationAnalysisRulePolicyDict,
)
from .consolidated_policy import ConsolidatedPolicy, ConsolidatedPolicyDict
from .enums.type_analysis_rule import TypeAnalysisRuleOrStr


class AnalysisRuleAwsCleanRoomsServiceOperationsApi(SdkBaseModel):
    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the associated collaboration."""

    type_: TypeAnalysisRuleOrStr = Field(alias="type")
    """The type of analysis rule."""

    name: str
    """The name for the analysis rule."""

    create_time: str = Field(alias="createTime")
    """The time the analysis rule was created."""

    update_time: str = Field(alias="updateTime")
    """The time the analysis rule was last updated."""

    policy: AnalysisRulePolicy
    """Exactly one member is set."""

    collaboration_policy: Optional[ConfiguredTableAssociationAnalysisRulePolicy] = Field(
        default=UNSET, alias="collaborationPolicy"
    )
    """Exactly one member is set."""

    consolidated_policy: Optional[ConsolidatedPolicy] = Field(default=UNSET, alias="consolidatedPolicy")
    """Exactly one member is set."""


class AnalysisRuleAwsCleanRoomsServiceOperationsApiDict(TypedDict):
    collaboration_id: str
    type_: TypeAnalysisRuleOrStr
    name: str
    create_time: str
    update_time: str
    policy: AnalysisRulePolicyDict
    collaboration_policy: NotRequired[ConfiguredTableAssociationAnalysisRulePolicyDict]
    consolidated_policy: NotRequired[ConsolidatedPolicyDict]
