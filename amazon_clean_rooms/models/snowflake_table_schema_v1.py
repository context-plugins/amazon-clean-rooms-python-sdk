from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SnowflakeTableSchemaV1(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The column name."""

    column_type: str = Field(alias="columnType")
    """The column's data type. Supported data types: ARRAY, BIGINT, BOOLEAN, CHAR, DATE, DECIMAL, DOUBLE, DOUBLE
    PRECISION, FLOAT, FLOAT4, INT, INTEGER, MAP, NUMERIC, NUMBER, REAL, SMALLINT, STRING, TIMESTAMP, TIMESTAMP_LTZ,
    TIMESTAMP_NTZ, DATETIME, TINYINT, VARCHAR, TEXT, CHARACTER."""


class SnowflakeTableSchemaV1Dict(TypedDict):
    column_name: str
    column_type: str
