from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code import CodeOrStr


class SchemaStatusReason(SdkBaseModel):
    code: CodeOrStr
    """The schema status reason code."""

    message: str
    """An explanation of the schema status reason code."""


class SchemaStatusReasonDict(TypedDict):
    code: CodeOrStr
    message: str
