from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdMappingTableInputReferenceConfig(SdkBaseModel):
    input_reference_arn: str = Field(alias="inputReferenceArn")
    """The Amazon Resource Name (ARN) of the referenced resource in Entity Resolution. Valid values are ID mapping
    workflow ARNs."""

    manage_resource_policies: bool = Field(alias="manageResourcePolicies")
    """When TRUE, Clean Rooms manages permissions for the ID mapping table resource. When FALSE, the resource owner
    manages permissions for the ID mapping table resource."""


class IdMappingTableInputReferenceConfigDict(TypedDict):
    input_reference_arn: str
    manage_resource_policies: bool
