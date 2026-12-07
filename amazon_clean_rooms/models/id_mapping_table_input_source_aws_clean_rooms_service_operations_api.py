from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_id_mapping_table_input_source import TypeIdMappingTableInputSourceOrStr


class IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApi(SdkBaseModel):
    id_namespace_association_id: str = Field(alias="idNamespaceAssociationId")
    """The unique identifier of the ID namespace association."""

    type_: TypeIdMappingTableInputSourceOrStr = Field(alias="type")
    """The type of the input source of the ID mapping table."""


class IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApiDict(TypedDict):
    id_namespace_association_id: str
    type_: TypeIdMappingTableInputSourceOrStr
