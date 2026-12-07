from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConfiguredTableAssociationSchemaTypeProperties(SdkBaseModel):
    configured_table_association_id: str = Field(alias="configuredTableAssociationId")
    """The unique identifier of the configured table association."""


class ConfiguredTableAssociationSchemaTypePropertiesDict(TypedDict):
    configured_table_association_id: str
