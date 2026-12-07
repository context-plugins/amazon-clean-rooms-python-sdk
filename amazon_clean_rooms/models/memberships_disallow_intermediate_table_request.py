from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsDisallowIntermediateTableRequest(SdkBaseModel):
    intermediate_table_name: str = Field(alias="intermediateTableName")
    """The name of the intermediate table to disallow."""

    include_descendants: Optional[bool] = Field(default=UNSET, alias="includeDescendants")
    """Specifies whether to cascade the disallow action to descendant intermediate tables. Default is true."""


class MembershipsDisallowIntermediateTableRequestDict(TypedDict):
    intermediate_table_name: str
    include_descendants: NotRequired[bool]
