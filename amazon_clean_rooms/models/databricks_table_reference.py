from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .databricks_connection_type import DatabricksConnectionType, DatabricksConnectionTypeDict


class DatabricksTableReference(SdkBaseModel):
    schema_name: str = Field(alias="schemaName")
    """Name of the Schema within Databricks."""

    table_name: str = Field(alias="tableName")
    """Name of the Table within Databricks."""

    workspace_url: str = Field(alias="workspaceUrl")
    """URL for the Databricks Workspace."""

    connection_type: DatabricksConnectionType = Field(alias="connectionType")
    """Exactly one member is set."""


class DatabricksTableReferenceDict(TypedDict):
    schema_name: str
    table_name: str
    workspace_url: str
    connection_type: DatabricksConnectionTypeDict
