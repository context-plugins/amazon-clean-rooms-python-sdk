from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntermediateTableColumn(SdkBaseModel):
    name: str
    """The name of the column."""

    type_: str = Field(alias="type")
    """The data type of the column."""


class IntermediateTableColumnDict(TypedDict):
    name: str
    type_: str
