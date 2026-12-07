from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedQueryError(SdkBaseModel):
    message: str
    """A description of why the query failed."""

    code: str
    """An error code for the error."""


class ProtectedQueryErrorDict(TypedDict):
    message: str
    code: str
