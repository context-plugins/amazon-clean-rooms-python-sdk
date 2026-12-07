from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .column import Column, ColumnDict


class IntermediateTableSchema(SdkBaseModel):
    columns: list[Column]
    """The list of columns in the intermediate table schema."""


class IntermediateTableSchemaDict(TypedDict):
    columns: list[ColumnDict]
