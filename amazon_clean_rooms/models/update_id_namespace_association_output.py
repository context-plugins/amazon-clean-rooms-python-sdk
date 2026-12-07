from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .id_namespace_association import IdNamespaceAssociation, IdNamespaceAssociationDict


class UpdateIdNamespaceAssociationOutput(SdkBaseModel):
    id_namespace_association: IdNamespaceAssociation = Field(alias="idNamespaceAssociation")


class UpdateIdNamespaceAssociationOutputDict(TypedDict):
    id_namespace_association: IdNamespaceAssociationDict
