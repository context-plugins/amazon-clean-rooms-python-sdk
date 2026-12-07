from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source_type import SourceTypeOrStr


class ColumnLineageEntry(SdkBaseModel):
    column: str
    """The name of the column in the intermediate table."""

    source_column: str = Field(alias="sourceColumn")
    """The name of the column in the source table."""

    source_name: str = Field(alias="sourceName")
    """The name of the source table."""

    source_id: str = Field(alias="sourceId")
    """The unique identifier of the source table."""

    source_type: SourceTypeOrStr = Field(alias="sourceType")
    """The type of the source table."""

    source_account_id: str = Field(alias="sourceAccountId")
    """The Amazon Web Services account ID of the owner of the source table."""


class ColumnLineageEntryDict(TypedDict):
    column: str
    source_column: str
    source_name: str
    source_id: str
    source_type: SourceTypeOrStr
    source_account_id: str
