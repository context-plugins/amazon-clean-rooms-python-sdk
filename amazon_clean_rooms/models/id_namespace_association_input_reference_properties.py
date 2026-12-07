from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.id_namespace_type import IdNamespaceTypeOrStr


class IdNamespaceAssociationInputReferenceProperties(SdkBaseModel):
    id_namespace_type: IdNamespaceTypeOrStr = Field(alias="idNamespaceType")
    """The ID namespace type for this ID namespace association."""

    id_mapping_workflows_supported: list[dict[str, Any]] = Field(alias="idMappingWorkflowsSupported")
    """Defines how ID mapping workflows are supported for this ID namespace association."""


class IdNamespaceAssociationInputReferencePropertiesDict(TypedDict):
    id_namespace_type: IdNamespaceTypeOrStr
    id_mapping_workflows_supported: list[dict[str, Any]]
