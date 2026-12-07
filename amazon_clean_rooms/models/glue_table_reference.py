from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.region_glue_table_reference import RegionGlueTableReferenceOrStr


class GlueTableReference(SdkBaseModel):
    region: Optional[RegionGlueTableReferenceOrStr] = UNSET
    """The Amazon Web Services Region where the Glue table is located. This parameter is required to uniquely identify
    and access tables across different Regions."""

    table_name: str = Field(alias="tableName")
    """The name of the Glue table."""

    database_name: str = Field(alias="databaseName")
    """The name of the database the Glue table belongs to."""


class GlueTableReferenceDict(TypedDict):
    region: NotRequired[RegionGlueTableReferenceOrStr]
    table_name: str
    database_name: str
