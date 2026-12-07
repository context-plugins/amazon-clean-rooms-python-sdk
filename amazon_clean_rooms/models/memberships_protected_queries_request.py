from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembershipsProtectedQueriesRequest(SdkBaseModel):
    target_status: str = Field(alias="targetStatus")
    """The target status of a query. Used to update the execution status of a currently running query."""


class MembershipsProtectedQueriesRequestDict(TypedDict):
    target_status: str
