from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the conflicting resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of the conflicting resource."""

    reason: Optional[str] = UNSET
    """A reason code for the exception."""


class ConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    reason: NotRequired[str]
