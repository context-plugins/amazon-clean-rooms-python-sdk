from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetSchemaError(SdkBaseModel):
    name: str
    """An error name for the error."""

    code: str
    """An error code for the error."""

    message: str
    """An error message for the error."""


class BatchGetSchemaErrorDict(TypedDict):
    name: str
    code: str
    message: str
