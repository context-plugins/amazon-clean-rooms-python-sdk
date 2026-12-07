from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsConfiguredaudiencemodelassociationsRequest(SdkBaseModel):
    configured_audience_model_arn: str = Field(alias="configuredAudienceModelArn")
    """A unique identifier for the configured audience model that you want to associate."""

    configured_audience_model_association_name: str = Field(alias="configuredAudienceModelAssociationName")
    """The name of the configured audience model association."""

    manage_resource_policies: bool = Field(alias="manageResourcePolicies")
    """When TRUE, indicates that the resource policy for the configured audience model resource being associated is
    configured for Clean Rooms to manage permissions related to the given collaboration. When FALSE, indicates that the
    configured audience model resource owner will manage permissions related to the given collaboration. Setting this to
    TRUE requires you to have permissions to create, update, and delete the resource policy for the cleanrooms-ml
    resource when you call the DeleteConfiguredAudienceModelAssociation resource. In addition, if you are the
    collaboration creator and specify TRUE, yo"""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    description: Optional[str] = UNSET
    """A description of the configured audience model association."""


class MembershipsConfiguredaudiencemodelassociationsRequestDict(TypedDict):
    configured_audience_model_arn: str
    configured_audience_model_association_name: str
    manage_resource_policies: bool
    tags: NotRequired[dict[str, str]]
    description: NotRequired[str]
