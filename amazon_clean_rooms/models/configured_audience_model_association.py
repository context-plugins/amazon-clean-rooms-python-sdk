from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfiguredAudienceModelAssociation(SdkBaseModel):
    id: str
    """A unique identifier of the configured audience model association."""

    arn: str
    """The Amazon Resource Name (ARN) of the configured audience model association."""

    configured_audience_model_arn: str = Field(alias="configuredAudienceModelArn")
    """The Amazon Resource Name (ARN) of the configured audience model that was used for this configured audience model
    association."""

    membership_id: str = Field(alias="membershipId")
    """A unique identifier for the membership that contains this configured audience model association."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership that contains this configured audience model association."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier of the collaboration that contains this configured audience model association."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains this configured audience model association."""

    name: str
    """The name of the configured audience model association."""

    manage_resource_policies: bool = Field(alias="manageResourcePolicies")
    """When TRUE, indicates that the resource policy for the configured audience model resource being associated is
    configured for Clean Rooms to manage permissions related to the given collaboration. When FALSE, indicates that the
    configured audience model resource owner will manage permissions related to the given collaboration."""

    description: Optional[str] = UNSET
    """The description of the configured audience model association."""

    create_time: str = Field(alias="createTime")
    """The time at which the configured audience model association was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the configured audience model association was updated."""


class ConfiguredAudienceModelAssociationDict(TypedDict):
    id: str
    arn: str
    configured_audience_model_arn: str
    membership_id: str
    membership_arn: str
    collaboration_id: str
    collaboration_arn: str
    name: str
    manage_resource_policies: bool
    description: NotRequired[str]
    create_time: str
    update_time: str
