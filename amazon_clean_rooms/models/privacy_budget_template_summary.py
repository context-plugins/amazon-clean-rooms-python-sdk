from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.privacy_budget_type_variant_jvvhnl import PrivacyBudgetTypeVariantJvvhnlOrStr


class PrivacyBudgetTemplateSummary(SdkBaseModel):
    id: str
    """The unique identifier of the privacy budget template."""

    arn: str
    """The ARN of the privacy budget template."""

    membership_id: str = Field(alias="membershipId")
    """The identifier for a membership resource."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the member who created the privacy budget template."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID of the collaboration that contains this privacy budget template."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The ARN of the collaboration that contains this privacy budget template."""

    privacy_budget_type: PrivacyBudgetTypeVariantJvvhnlOrStr = Field(alias="privacyBudgetType")
    """The type of the privacy budget template."""

    create_time: str = Field(alias="createTime")
    """The time at which the privacy budget template was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the privacy budget template was updated."""


class PrivacyBudgetTemplateSummaryDict(TypedDict):
    id: str
    arn: str
    membership_id: str
    membership_arn: str
    collaboration_id: str
    collaboration_arn: str
    privacy_budget_type: PrivacyBudgetTypeVariantJvvhnlOrStr
    create_time: str
    update_time: str
