from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .id_mapping_table import IdMappingTable, IdMappingTableDict


class UpdateIdMappingTableOutput(SdkBaseModel):
    id_mapping_table: IdMappingTable = Field(alias="idMappingTable")


class UpdateIdMappingTableOutputDict(TypedDict):
    id_mapping_table: IdMappingTableDict
