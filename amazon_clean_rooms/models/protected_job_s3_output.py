from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedJobS3Output(SdkBaseModel):
    location: str
    """The S3 location for the protected job output."""


class ProtectedJobS3OutputDict(TypedDict):
    location: str
