from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollaborationConfiguredAudienceModelAssociation(SdkBaseModel):
    id: str
    """The identifier of the configured audience model association."""

    arn: str
    """The Amazon Resource Name (ARN) of the configured audience model association."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier for the collaboration that the configured audience model associations belong to. Accepts
    collaboration ID."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the configured audience model's associated collaboration."""

    configured_audience_model_arn: str = Field(alias="configuredAudienceModelArn")
    """The Amazon Resource Name (ARN) of the configure audience model."""

    name: str
    """The name of the configured audience model association."""

    description: Optional[str] = UNSET
    """The description of the configured audience model association."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Only supports Amazon Web Services account ID."""

    create_time: str = Field(alias="createTime")
    """The time at which the configured audience model association was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the configured audience model association was updated."""


class CollaborationConfiguredAudienceModelAssociationDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    configured_audience_model_arn: str
    name: str
    description: NotRequired[str]
    creator_account_id: str
    create_time: str
    update_time: str
