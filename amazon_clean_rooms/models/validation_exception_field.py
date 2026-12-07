from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the input parameter."""

    message: str
    """A message for the input validation error."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
