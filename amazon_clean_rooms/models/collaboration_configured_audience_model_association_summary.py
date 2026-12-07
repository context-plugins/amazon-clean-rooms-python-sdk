from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollaborationConfiguredAudienceModelAssociationSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the configured audience model association."""

    create_time: str = Field(alias="createTime")
    """The time at which the configured audience model association was created."""

    id: str
    """The identifier of the configured audience model association."""

    name: str
    """The name of the configured audience model association."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the configured audience model association was updated."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the configured audience model's associated collaboration."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier for the collaboration that the configured audience model associations belong to. Accepts
    collaboration ID."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Only supports Amazon Web Services account ID."""

    description: Optional[str] = UNSET
    """The description of the configured audience model association."""


class CollaborationConfiguredAudienceModelAssociationSummaryDict(TypedDict):
    arn: str
    create_time: str
    id: str
    name: str
    update_time: str
    collaboration_arn: str
    collaboration_id: str
    creator_account_id: str
    description: NotRequired[str]
