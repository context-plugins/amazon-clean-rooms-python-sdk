from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_query_distribute_output_configuration_location import (
    ProtectedQueryDistributeOutputConfigurationLocation,
    ProtectedQueryDistributeOutputConfigurationLocationDict,
)


class ProtectedQueryDistributeOutputConfiguration(SdkBaseModel):
    locations: list[ProtectedQueryDistributeOutputConfigurationLocation]
    """A list of locations where you want to distribute the protected query results. Each location must specify either
    an S3 destination or a collaboration member destination. You can't specify more than one S3 location. You can't
    specify the query runner's account as a member location. You must include either an S3 or member output
    configuration for each location, but not both."""


class ProtectedQueryDistributeOutputConfigurationDict(TypedDict):
    locations: list[ProtectedQueryDistributeOutputConfigurationLocationDict]
