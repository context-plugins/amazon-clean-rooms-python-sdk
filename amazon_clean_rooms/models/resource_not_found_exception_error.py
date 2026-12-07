from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The Id of the missing resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of the missing resource."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
