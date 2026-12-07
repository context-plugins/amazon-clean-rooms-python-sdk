from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_aws_clean_rooms_service_idmappingtables_api import TypeAwsCleanRoomsServiceIdmappingtablesApiOrStr


class IdMappingTableInputSource(SdkBaseModel):
    id_namespace_association_id: str = Field(alias="idNamespaceAssociationId")
    """The unique identifier of the ID namespace association."""

    type_: TypeAwsCleanRoomsServiceIdmappingtablesApiOrStr = Field(alias="type")
    """The type of the input source of the ID mapping table."""


class IdMappingTableInputSourceDict(TypedDict):
    id_namespace_association_id: str
    type_: TypeAwsCleanRoomsServiceIdmappingtablesApiOrStr
