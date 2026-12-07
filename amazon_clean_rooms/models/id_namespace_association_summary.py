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


class IdNamespaceAssociationSummary(SdkBaseModel):
    membership_id: str = Field(alias="membershipId")
    """The unique identifier of the membership resource for this ID namespace association."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership resource for this ID namespace association."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains this ID namespace association."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this ID namespace association."""

    create_time: str = Field(alias="createTime")
    """The time at which this ID namespace association was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which this ID namespace association has been updated."""

    id: str
    """The unique identifier of this ID namespace association."""

    arn: str
    """The Amazon Resource Name (ARN) of this ID namespace association."""

    input_reference_config: IdNamespaceAssociationInputReferenceConfig = Field(alias="inputReferenceConfig")
    name: str
    """The name of the ID namespace association."""

    description: Optional[str] = UNSET
    """The description of the ID namespace association."""

    input_reference_properties: IdNamespaceAssociationInputReferencePropertiesSummary = Field(
        alias="inputReferenceProperties"
    )


class IdNamespaceAssociationSummaryDict(TypedDict):
    membership_id: str
    membership_arn: str
    collaboration_arn: str
    collaboration_id: str
    create_time: str
    update_time: str
    id: str
    arn: str
    input_reference_config: IdNamespaceAssociationInputReferenceConfigDict
    name: str
    description: NotRequired[str]
    input_reference_properties: IdNamespaceAssociationInputReferencePropertiesSummaryDict
