from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_collaboration_privacy_budget_summary import TypeCollaborationPrivacyBudgetSummaryOrStr
from .privacy_budget import PrivacyBudget, PrivacyBudgetDict


class CollaborationPrivacyBudgetSummary(SdkBaseModel):
    id: str
    """The unique identifier of the collaboration privacy budget."""

    privacy_budget_template_id: str = Field(alias="privacyBudgetTemplateId")
    """The unique identifier of the collaboration privacy budget template."""

    privacy_budget_template_arn: str = Field(alias="privacyBudgetTemplateArn")
    """The ARN of the collaboration privacy budget template."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that includes this privacy budget."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The ARN of the collaboration that includes this privacy budget."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique identifier of the account that created this privacy budget."""

    type_: TypeCollaborationPrivacyBudgetSummaryOrStr = Field(alias="type")
    """The type of privacy budget template."""

    create_time: str = Field(alias="createTime")
    """The time at which the privacy budget was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the privacy budget was updated."""

    budget: PrivacyBudget
    """Exactly one member is set."""


class CollaborationPrivacyBudgetSummaryDict(TypedDict):
    id: str
    privacy_budget_template_id: str
    privacy_budget_template_arn: str
    collaboration_id: str
    collaboration_arn: str
    creator_account_id: str
    type_: TypeCollaborationPrivacyBudgetSummaryOrStr
    create_time: str
    update_time: str
    budget: PrivacyBudgetDict
