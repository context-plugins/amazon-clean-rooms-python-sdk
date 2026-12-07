from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_query_output import ProtectedQueryOutput, ProtectedQueryOutputDict


class ProtectedQueryResult(SdkBaseModel):
    output: ProtectedQueryOutput
    """Exactly one member is set."""


class ProtectedQueryResultDict(TypedDict):
    output: ProtectedQueryOutputDict
