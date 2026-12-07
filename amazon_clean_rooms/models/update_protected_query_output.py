from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_query import ProtectedQuery, ProtectedQueryDict


class UpdateProtectedQueryOutput(SdkBaseModel):
    protected_query: ProtectedQuery = Field(alias="protectedQuery")


class UpdateProtectedQueryOutputDict(TypedDict):
    protected_query: ProtectedQueryDict
