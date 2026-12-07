from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_namespace_association_input_reference_config import (
    IdNamespaceAssociationInputReferenceConfig,
    IdNamespaceAssociationInputReferenceConfigDict,
)
from .id_namespace_association_input_reference_properties_summary import (
    IdNamespaceAssociationInputReferencePropertiesSummary,
    IdNamespaceAssociationInputReferencePropertiesSummaryDict,
)


class CollaborationIdNamespaceAssociationSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the collaboration ID namespace association."""

    create_time: str = Field(alias="createTime")
    """The time at which the collaboration ID namespace association was created."""

    id: str
    """The unique identifier of the collaboration ID namespace association."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the collaboration ID namespace association was updated."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains this collaboration ID namespace association."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this collaboration ID namespace association."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The Amazon Web Services account that created this collaboration ID namespace association."""

    input_reference_config: IdNamespaceAssociationInputReferenceConfig = Field(alias="inputReferenceConfig")
    name: str
    """The name of the collaboration ID namespace association."""

    description: Optional[str] = UNSET
    """The description of the collaboration ID namepsace association."""

    input_reference_properties: IdNamespaceAssociationInputReferencePropertiesSummary = Field(
        alias="inputReferenceProperties"
    )


class CollaborationIdNamespaceAssociationSummaryDict(TypedDict):
    arn: str
    create_time: str
    id: str
    update_time: str
    collaboration_arn: str
    collaboration_id: str
    creator_account_id: str
    input_reference_config: IdNamespaceAssociationInputReferenceConfigDict
    name: str
    description: NotRequired[str]
    input_reference_properties: IdNamespaceAssociationInputReferencePropertiesSummaryDict
