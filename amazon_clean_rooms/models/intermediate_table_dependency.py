from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.parent_type import ParentTypeOrStr
from .enums.type_aws_clean_rooms_service_intermediatetables_api import (
    TypeAwsCleanRoomsServiceIntermediatetablesApiOrStr,
)


class IntermediateTableDependency(SdkBaseModel):
    id: str
    """The unique identifier of the dependency table."""

    name: str
    """The name of the dependency table."""

    type_: TypeAwsCleanRoomsServiceIntermediatetablesApiOrStr = Field(alias="type")
    """The type of the dependency table."""

    parent_type: ParentTypeOrStr = Field(alias="parentType")
    """The type of dependency, either direct or indirect. A direct dependency is a table explicitly referenced in the
    stored query. An indirect dependency is a table referenced through another intermediate table."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The Amazon Web Services account ID of the member who owns the dependency table."""


class IntermediateTableDependencyDict(TypedDict):
    id: str
    name: str
    type_: TypeAwsCleanRoomsServiceIntermediatetablesApiOrStr
    parent_type: ParentTypeOrStr
    creator_account_id: str
