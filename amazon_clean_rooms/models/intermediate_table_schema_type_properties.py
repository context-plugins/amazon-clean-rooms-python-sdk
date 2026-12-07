from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntermediateTableSchemaTypeProperties(SdkBaseModel):
    intermediate_table_id: str = Field(alias="intermediateTableId")
    """The unique identifier of the intermediate table."""


class IntermediateTableSchemaTypePropertiesDict(TypedDict):
    intermediate_table_id: str
