from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: str
    """The bucket name."""

    key: str
    """The object key."""


class S3LocationDict(TypedDict):
    bucket: str
    key: str
