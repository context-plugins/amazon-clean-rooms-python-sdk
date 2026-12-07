from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configured_table_association_schema_type_properties import (
    ConfiguredTableAssociationSchemaTypeProperties,
    ConfiguredTableAssociationSchemaTypePropertiesDict,
)
from .id_mapping_table_schema_type_properties import (
    IdMappingTableSchemaTypeProperties,
    IdMappingTableSchemaTypePropertiesDict,
)
from .intermediate_table_schema_type_properties import (
    IntermediateTableSchemaTypeProperties,
    IntermediateTableSchemaTypePropertiesDict,
)


class SchemaTypeProperties(SdkBaseModel):
    """Exactly one member is set."""

    id_mapping_table: Optional[IdMappingTableSchemaTypeProperties] = Field(default=UNSET, alias="idMappingTable")
    intermediate_table: Optional[IntermediateTableSchemaTypeProperties] = Field(
        default=UNSET, alias="intermediateTable"
    )
    configured_table_association: Optional[ConfiguredTableAssociationSchemaTypeProperties] = Field(
        default=UNSET, alias="configuredTableAssociation"
    )


class SchemaTypePropertiesDict(TypedDict):
    id_mapping_table: NotRequired[IdMappingTableSchemaTypePropertiesDict]
    intermediate_table: NotRequired[IntermediateTableSchemaTypePropertiesDict]
    configured_table_association: NotRequired[ConfiguredTableAssociationSchemaTypePropertiesDict]
