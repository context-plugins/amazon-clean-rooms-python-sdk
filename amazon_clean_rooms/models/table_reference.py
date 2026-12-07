from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .athena_table_reference import AthenaTableReference, AthenaTableReferenceDict
from .databricks_table_reference import DatabricksTableReference, DatabricksTableReferenceDict
from .glue_table_reference import GlueTableReference, GlueTableReferenceDict
from .snowflake_table_reference import SnowflakeTableReference, SnowflakeTableReferenceDict


class TableReference(SdkBaseModel):
    """Exactly one member is set."""

    glue: Optional[GlueTableReference] = UNSET
    snowflake: Optional[SnowflakeTableReference] = UNSET
    athena: Optional[AthenaTableReference] = UNSET
    databricks: Optional[DatabricksTableReference] = UNSET


class TableReferenceDict(TypedDict):
    glue: NotRequired[GlueTableReferenceDict]
    snowflake: NotRequired[SnowflakeTableReferenceDict]
    athena: NotRequired[AthenaTableReferenceDict]
    databricks: NotRequired[DatabricksTableReferenceDict]
