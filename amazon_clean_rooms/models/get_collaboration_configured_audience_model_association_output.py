from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration_configured_audience_model_association import (
    CollaborationConfiguredAudienceModelAssociation,
    CollaborationConfiguredAudienceModelAssociationDict,
)


class GetCollaborationConfiguredAudienceModelAssociationOutput(SdkBaseModel):
    collaboration_configured_audience_model_association: CollaborationConfiguredAudienceModelAssociation = Field(
        alias="collaborationConfiguredAudienceModelAssociation"
    )


class GetCollaborationConfiguredAudienceModelAssociationOutputDict(TypedDict):
    collaboration_configured_audience_model_association: CollaborationConfiguredAudienceModelAssociationDict
