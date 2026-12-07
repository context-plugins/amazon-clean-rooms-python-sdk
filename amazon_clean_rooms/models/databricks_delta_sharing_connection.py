from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatabricksDeltaSharingConnection(SdkBaseModel):
    delta_share_endpoint: str = Field(alias="deltaShareEndpoint")
    """The base URL of a Delta Sharing server that hosts shared datasets."""

    share_name: str = Field(alias="shareName")
    """Name of the Share used for OpenSharing (Delta Sharing) the Databricks Table."""


class DatabricksDeltaSharingConnectionDict(TypedDict):
    delta_share_endpoint: str
    share_name: str
