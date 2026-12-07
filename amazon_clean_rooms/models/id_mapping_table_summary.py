from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_table_input_reference_config import (
    IdMappingTableInputReferenceConfig,
    IdMappingTableInputReferenceConfigDict,
)


class IdMappingTableSummary(SdkBaseModel):
    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains this ID mapping table."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains this ID mapping table."""

    membership_id: str = Field(alias="membershipId")
    """The unique identifier of the membership resource for this ID mapping table."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership resource for this ID mapping table."""

    create_time: str = Field(alias="createTime")
    """The time at which this ID mapping table was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which this ID mapping table was updated."""

    id: str
    """The unique identifier of this ID mapping table."""

    arn: str
    """The Amazon Resource Name (ARN) of this ID mapping table."""

    description: Optional[str] = UNSET
    """The description of this ID mapping table."""

    input_reference_config: IdMappingTableInputReferenceConfig = Field(alias="inputReferenceConfig")
    name: str
    """The name of this ID mapping table."""


class IdMappingTableSummaryDict(TypedDict):
    collaboration_arn: str
    collaboration_id: str
    membership_id: str
    membership_arn: str
    create_time: str
    update_time: str
    id: str
    arn: str
    description: NotRequired[str]
    input_reference_config: IdMappingTableInputReferenceConfigDict
    name: str
