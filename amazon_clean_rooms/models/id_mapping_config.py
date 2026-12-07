from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdMappingConfig(SdkBaseModel):
    allow_use_as_dimension_column: bool = Field(alias="allowUseAsDimensionColumn")
    """An indicator as to whether you can use your column as a dimension column in the ID mapping table (TRUE) or not
    (FALSE). Default is FALSE."""


class IdMappingConfigDict(TypedDict):
    allow_use_as_dimension_column: bool
