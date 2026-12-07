from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_constraint_require_overlap import QueryConstraintRequireOverlap, QueryConstraintRequireOverlapDict


class QueryConstraint(SdkBaseModel):
    """Exactly one member is set."""

    require_overlap: Optional[QueryConstraintRequireOverlap] = Field(default=UNSET, alias="requireOverlap")


class QueryConstraintDict(TypedDict):
    require_overlap: NotRequired[QueryConstraintRequireOverlapDict]
