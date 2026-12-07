from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .databricks_delta_sharing_connection import DatabricksDeltaSharingConnection, DatabricksDeltaSharingConnectionDict


class DatabricksConnectionType(SdkBaseModel):
    """Exactly one member is set."""

    delta_sharing: Optional[DatabricksDeltaSharingConnection] = Field(default=UNSET, alias="deltaSharing")


class DatabricksConnectionTypeDict(TypedDict):
    delta_sharing: NotRequired[DatabricksDeltaSharingConnectionDict]
