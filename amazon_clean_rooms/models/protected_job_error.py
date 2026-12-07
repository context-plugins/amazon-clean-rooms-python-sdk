from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedJobError(SdkBaseModel):
    message: str
    """The message for the protected job error."""

    code: str
    """The error code for the protected job."""


class ProtectedJobErrorDict(TypedDict):
    message: str
    code: str
