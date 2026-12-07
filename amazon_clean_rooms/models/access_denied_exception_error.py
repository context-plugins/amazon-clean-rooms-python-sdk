from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    reason: Optional[str] = UNSET
    """A reason code for the exception."""


class AccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[str]
