from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_config import IdMappingConfig, IdMappingConfigDict
from .id_namespace_association_input_reference_config import (
    IdNamespaceAssociationInputReferenceConfig,
    IdNamespaceAssociationInputReferenceConfigDict,
)
from .id_namespace_association_input_reference_properties import (
    IdNamespaceAssociationInputReferenceProperties,
    IdNamespaceAssociationInputReferencePropertiesDict,
)


class CollaborationIdNamespaceAssociation(SdkBaseModel):
    id: str
    """The unique identifier of the collaboration ID namespace association."""

    arn: str
    """The Amazon Resource Name (ARN) of the collaboration ID namespace association."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains the collaboration ID namespace association."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains the collaboration ID namespace association."""

    name: str
    """The name of the collaboration ID namespace association."""

    description: Optional[str] = UNSET
    """The description of the collaboration ID namespace association."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique identifier of the Amazon Web Services account that created the collaboration ID namespace
    association."""

    create_time: str = Field(alias="createTime")
    """The time at which the collaboration ID namespace association was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the collaboration ID namespace was updated."""

    input_reference_config: IdNamespaceAssociationInputReferenceConfig = Field(alias="inputReferenceConfig")
    input_reference_properties: IdNamespaceAssociationInputReferenceProperties = Field(alias="inputReferenceProperties")
    id_mapping_config: Optional[IdMappingConfig] = Field(default=UNSET, alias="idMappingConfig")


class CollaborationIdNamespaceAssociationDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    name: str
    description: NotRequired[str]
    creator_account_id: str
    create_time: str
    update_time: str
    input_reference_config: IdNamespaceAssociationInputReferenceConfigDict
    input_reference_properties: IdNamespaceAssociationInputReferencePropertiesDict
    id_mapping_config: NotRequired[IdMappingConfigDict]
