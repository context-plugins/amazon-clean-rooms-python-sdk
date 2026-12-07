from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfiguredAudienceModelAssociationSummary(SdkBaseModel):
    membership_id: str = Field(alias="membershipId")
    """A unique identifier of the membership that contains the configured audience model association."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership that contains the configured audience model association."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains the configured audience model association."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier of the collaboration that configured audience model is associated with."""

    create_time: str = Field(alias="createTime")
    """The time at which the configured audience model association was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the configured audience model association was updated."""

    id: str
    """A unique identifier of the configured audience model association."""

    arn: str
    """The Amazon Resource Name (ARN) of the configured audience model association."""

    name: str
    """The name of the configured audience model association."""

    configured_audience_model_arn: str = Field(alias="configuredAudienceModelArn")
    """The Amazon Resource Name (ARN) of the configured audience model that was used for this configured audience model
    association."""

    description: Optional[str] = UNSET
    """The description of the configured audience model association."""


class ConfiguredAudienceModelAssociationSummaryDict(TypedDict):
    membership_id: str
    membership_arn: str
    collaboration_arn: str
    collaboration_id: str
    create_time: str
    update_time: str
    id: str
    arn: str
    name: str
    configured_audience_model_arn: str
    description: NotRequired[str]
