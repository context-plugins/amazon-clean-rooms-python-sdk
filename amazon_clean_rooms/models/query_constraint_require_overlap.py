from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryConstraintRequireOverlap(SdkBaseModel):
    columns: Optional[list[str]] = UNSET
    """The columns that are required to overlap."""


class QueryConstraintRequireOverlapDict(TypedDict):
    columns: NotRequired[list[str]]
