from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .snowflake_table_schema import SnowflakeTableSchema, SnowflakeTableSchemaDict


class SnowflakeTableReference(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The secret ARN of the Snowflake table reference."""

    account_identifier: str = Field(alias="accountIdentifier")
    """The account identifier for the Snowflake table reference."""

    database_name: str = Field(alias="databaseName")
    """The name of the database the Snowflake table belongs to."""

    table_name: str = Field(alias="tableName")
    """The name of the Snowflake table."""

    schema_name: str = Field(alias="schemaName")
    """The schema name of the Snowflake table reference."""

    table_schema: SnowflakeTableSchema = Field(alias="tableSchema")
    """Exactly one member is set."""


class SnowflakeTableReferenceDict(TypedDict):
    secret_arn: str
    account_identifier: str
    database_name: str
    table_name: str
    schema_name: str
    table_schema: SnowflakeTableSchemaDict
