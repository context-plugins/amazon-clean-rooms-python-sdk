from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedQueryS3Output(SdkBaseModel):
    location: str
    """The S3 location of the result."""


class ProtectedQueryS3OutputDict(TypedDict):
    location: str
