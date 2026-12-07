from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.region import RegionOrStr


class AthenaTableReference(SdkBaseModel):
    region: Optional[RegionOrStr] = UNSET
    """The Amazon Web Services Region where the Athena table is located. This parameter is required to uniquely identify
    and access tables across different Regions."""

    work_group: str = Field(alias="workGroup")
    """The workgroup of the Athena table reference."""

    output_location: Optional[str] = Field(default=UNSET, alias="outputLocation")
    """The output location for the Athena table."""

    database_name: str = Field(alias="databaseName")
    """The database name."""

    table_name: str = Field(alias="tableName")
    """The table reference."""

    catalog_name: Optional[str] = Field(default=UNSET, alias="catalogName")
    """The catalog name."""


class AthenaTableReferenceDict(TypedDict):
    region: NotRequired[RegionOrStr]
    work_group: str
    output_location: NotRequired[str]
    database_name: str
    table_name: str
    catalog_name: NotRequired[str]
