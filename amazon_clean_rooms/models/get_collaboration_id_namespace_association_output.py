from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration_id_namespace_association import (
    CollaborationIdNamespaceAssociation,
    CollaborationIdNamespaceAssociationDict,
)


class GetCollaborationIdNamespaceAssociationOutput(SdkBaseModel):
    collaboration_id_namespace_association: CollaborationIdNamespaceAssociation = Field(
        alias="collaborationIdNamespaceAssociation"
    )


class GetCollaborationIdNamespaceAssociationOutputDict(TypedDict):
    collaboration_id_namespace_association: CollaborationIdNamespaceAssociationDict
