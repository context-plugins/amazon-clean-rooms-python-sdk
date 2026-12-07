from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .child_resource import ChildResource, ChildResourceDict
from .id_mapping_table_input_reference_config import (
    IdMappingTableInputReferenceConfig,
    IdMappingTableInputReferenceConfigDict,
)
from .id_mapping_table_input_reference_properties import (
    IdMappingTableInputReferenceProperties,
    IdMappingTableInputReferencePropertiesDict,
)


class IdMappingTable(SdkBaseModel):
    id: str
    """The unique identifier of the ID mapping table."""

    arn: str
    """The Amazon Resource Name (ARN) of the ID mapping table."""

    input_reference_config: IdMappingTableInputReferenceConfig = Field(alias="inputReferenceConfig")
    membership_id: str = Field(alias="membershipId")
    """The unique identifier of the membership resource for the ID mapping table."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership resource for the ID mapping table."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this ID mapping table."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains this ID mapping table."""

    description: Optional[str] = UNSET
    """The description of the ID mapping table."""

    name: str
    """The name of the ID mapping table."""

    create_time: str = Field(alias="createTime")
    """The time at which the ID mapping table was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the ID mapping table was updated."""

    input_reference_properties: IdMappingTableInputReferenceProperties = Field(alias="inputReferenceProperties")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services KMS key."""

    child_resources: Optional[list[ChildResource]] = Field(default=UNSET, alias="childResources")
    """The child resources that depend on this ID mapping table."""


class IdMappingTableDict(TypedDict):
    id: str
    arn: str
    input_reference_config: IdMappingTableInputReferenceConfigDict
    membership_id: str
    membership_arn: str
    collaboration_id: str
    collaboration_arn: str
    description: NotRequired[str]
    name: str
    create_time: str
    update_time: str
    input_reference_properties: IdMappingTableInputReferencePropertiesDict
    kms_key_arn: NotRequired[str]
    child_resources: NotRequired[list[ChildResourceDict]]
