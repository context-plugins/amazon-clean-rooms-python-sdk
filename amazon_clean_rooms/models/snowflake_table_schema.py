from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snowflake_table_schema_v1 import SnowflakeTableSchemaV1, SnowflakeTableSchemaV1Dict


class SnowflakeTableSchema(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[list[SnowflakeTableSchemaV1]] = UNSET
    """The schema of a Snowflake table."""


class SnowflakeTableSchemaDict(TypedDict):
    v1: NotRequired[list[SnowflakeTableSchemaV1Dict]]
