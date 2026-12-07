from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_config import IdMappingConfig, IdMappingConfigDict


class MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation(SdkBaseModel):
    name: Optional[str] = UNSET
    """A new name for the ID namespace association."""

    description: Optional[str] = UNSET
    """A new description for the ID namespace association."""

    id_mapping_config: Optional[IdMappingConfig] = Field(default=UNSET, alias="idMappingConfig")


class MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    id_mapping_config: NotRequired[IdMappingConfigDict]
