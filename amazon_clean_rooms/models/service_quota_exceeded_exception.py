from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededException(SdkBaseModel):
    message: str
    quota_name: str = Field(alias="quotaName")
    """The name of the quota."""

    quota_value: float = Field(alias="quotaValue")
    """The value of the quota."""


class ServiceQuotaExceededExceptionDict(TypedDict):
    message: str
    quota_name: str
    quota_value: float
