from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.privacy_budget_type_variant_jvvhnl import PrivacyBudgetTypeVariantJvvhnlOrStr


class CollaborationPrivacyBudgetTemplateSummary(SdkBaseModel):
    id: str
    """The unique identifier of the collaboration privacy budget template."""

    arn: str
    """The ARN of the collaboration privacy budget template."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this collaboration privacy budget template."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The ARN of the collaboration that contains this collaboration privacy budget template."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique identifier of the account that created this collaboration privacy budget template."""

    privacy_budget_type: PrivacyBudgetTypeVariantJvvhnlOrStr = Field(alias="privacyBudgetType")
    """The type of the privacy budget template."""

    create_time: str = Field(alias="createTime")
    """The time at which the collaboration privacy budget template was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the collaboration privacy budget template was updated."""


class CollaborationPrivacyBudgetTemplateSummaryDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    creator_account_id: str
    privacy_budget_type: PrivacyBudgetTypeVariantJvvhnlOrStr
    create_time: str
    update_time: str
