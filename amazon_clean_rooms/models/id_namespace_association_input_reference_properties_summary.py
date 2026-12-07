from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.id_namespace_type import IdNamespaceTypeOrStr


class IdNamespaceAssociationInputReferencePropertiesSummary(SdkBaseModel):
    id_namespace_type: IdNamespaceTypeOrStr = Field(alias="idNamespaceType")
    """The ID namespace type for this ID namespace association."""


class IdNamespaceAssociationInputReferencePropertiesSummaryDict(TypedDict):
    id_namespace_type: IdNamespaceTypeOrStr
