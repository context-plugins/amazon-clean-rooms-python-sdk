from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Column(SdkBaseModel):
    name: str
    """The name of the column."""

    type_: str = Field(alias="type")
    """The type of the column."""


class ColumnDict(TypedDict):
    name: str
    type_: str
