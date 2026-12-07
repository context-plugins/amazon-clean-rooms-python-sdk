from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_status import ResourceStatusOrStr


class ChildResource(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The unique identifier of the child resource."""

    resource_type: Literal["INTERMEDIATE_TABLE"] = Field(default="INTERMEDIATE_TABLE", alias="resourceType")
    """The type of the child resource."""

    resource_name: str = Field(alias="resourceName")
    """The name of the child resource."""

    owner_account_id: str = Field(alias="ownerAccountId")
    """The Amazon Web Services account ID of the member who owns the child resource."""

    resource_status: Optional[ResourceStatusOrStr] = Field(default=UNSET, alias="resourceStatus")
    """The current status of the child resource."""


class ChildResourceDict(TypedDict):
    resource_id: NotRequired[str]
    resource_type: Literal["INTERMEDIATE_TABLE"]
    resource_name: str
    owner_account_id: str
    resource_status: NotRequired[ResourceStatusOrStr]
