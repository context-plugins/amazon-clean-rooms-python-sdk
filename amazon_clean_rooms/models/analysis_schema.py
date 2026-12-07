from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisSchema(SdkBaseModel):
    referenced_tables: Optional[list[str]] = Field(default=UNSET, alias="referencedTables")
    """The tables referenced in the analysis schema."""


class AnalysisSchemaDict(TypedDict):
    referenced_tables: NotRequired[list[str]]
