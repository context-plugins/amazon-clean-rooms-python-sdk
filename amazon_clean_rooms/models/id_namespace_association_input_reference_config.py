from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdNamespaceAssociationInputReferenceConfig(SdkBaseModel):
    input_reference_arn: str = Field(alias="inputReferenceArn")
    """The Amazon Resource Name (ARN) of the Entity Resolution resource that is being associated to the collaboration.
    Valid resource ARNs are from the ID namespaces that you own."""

    manage_resource_policies: bool = Field(alias="manageResourcePolicies")
    """When TRUE, Clean Rooms manages permissions for the ID namespace association resource. When FALSE, the resource
    owner manages permissions for the ID namespace association resource."""


class IdNamespaceAssociationInputReferenceConfigDict(TypedDict):
    input_reference_arn: str
    manage_resource_policies: bool
