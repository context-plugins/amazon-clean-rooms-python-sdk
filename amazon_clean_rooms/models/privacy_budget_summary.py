from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_privacy_budget_summary import TypePrivacyBudgetSummaryOrStr
from .privacy_budget import PrivacyBudget, PrivacyBudgetDict


class PrivacyBudgetSummary(SdkBaseModel):
    id: str
    """The unique identifier of the privacy budget."""

    privacy_budget_template_id: str = Field(alias="privacyBudgetTemplateId")
    """The unique identifier of the privacy budget template."""

    privacy_budget_template_arn: str = Field(alias="privacyBudgetTemplateArn")
    """The ARN of the privacy budget template."""

    membership_id: str = Field(alias="membershipId")
    """The identifier for a membership resource."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the member who created the privacy budget summary."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this privacy budget."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The ARN of the collaboration that contains this privacy budget."""

    type_: TypePrivacyBudgetSummaryOrStr = Field(alias="type")
    """Specifies the type of the privacy budget."""

    create_time: str = Field(alias="createTime")
    """The time at which the privacy budget was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the privacy budget was updated."""

    budget: PrivacyBudget
    """Exactly one member is set."""


class PrivacyBudgetSummaryDict(TypedDict):
    id: str
    privacy_budget_template_id: str
    privacy_budget_template_arn: str
    membership_id: str
    membership_arn: str
    collaboration_id: str
    collaboration_arn: str
    type_: TypePrivacyBudgetSummaryOrStr
    create_time: str
    update_time: str
    budget: PrivacyBudgetDict
