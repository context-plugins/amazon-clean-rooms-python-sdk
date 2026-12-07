from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_config import IdMappingConfig, IdMappingConfigDict
from .id_namespace_association_input_reference_config import (
    IdNamespaceAssociationInputReferenceConfig,
    IdNamespaceAssociationInputReferenceConfigDict,
)


class MembershipsIdnamespaceassociationsRequest(SdkBaseModel):
    input_reference_config: IdNamespaceAssociationInputReferenceConfig = Field(alias="inputReferenceConfig")
    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    name: str
    """The name for the ID namespace association."""

    description: Optional[str] = UNSET
    """The description of the ID namespace association."""

    id_mapping_config: Optional[IdMappingConfig] = Field(default=UNSET, alias="idMappingConfig")


class MembershipsIdnamespaceassociationsRequestDict(TypedDict):
    input_reference_config: IdNamespaceAssociationInputReferenceConfigDict
    tags: NotRequired[dict[str, str]]
    name: str
    description: NotRequired[str]
    id_mapping_config: NotRequired[IdMappingConfigDict]
