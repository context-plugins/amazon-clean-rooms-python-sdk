from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_table_input_source_aws_clean_rooms_service_operations_api import (
    IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApi,
    IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApiDict,
)


class IdMappingTableSchemaTypeProperties(SdkBaseModel):
    id_mapping_table_input_source: list[IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApi] = Field(
        alias="idMappingTableInputSource"
    )
    """Defines which ID namespace associations are used to create the ID mapping table."""

    id_mapping_table_id: Optional[str] = Field(default=UNSET, alias="idMappingTableId")
    """The unique identifier of the ID mapping table."""


class IdMappingTableSchemaTypePropertiesDict(TypedDict):
    id_mapping_table_input_source: list[IdMappingTableInputSourceAwsCleanRoomsServiceOperationsApiDict]
    id_mapping_table_id: NotRequired[str]
