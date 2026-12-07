from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .id_mapping_table_input_source import IdMappingTableInputSource, IdMappingTableInputSourceDict


class IdMappingTableInputReferenceProperties(SdkBaseModel):
    id_mapping_table_input_source: list[IdMappingTableInputSource] = Field(alias="idMappingTableInputSource")
    """The input source of the ID mapping table."""


class IdMappingTableInputReferencePropertiesDict(TypedDict):
    id_mapping_table_input_source: list[IdMappingTableInputSourceDict]
