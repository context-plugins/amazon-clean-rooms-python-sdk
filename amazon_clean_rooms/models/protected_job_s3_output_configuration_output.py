from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProtectedJobS3OutputConfigurationOutput(SdkBaseModel):
    bucket: str
    """The S3 bucket for job output."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The S3 prefix to unload the protected job results."""


class ProtectedJobS3OutputConfigurationOutputDict(TypedDict):
    bucket: str
    key_prefix: NotRequired[str]
