from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .column_lineage_entry import ColumnLineageEntry, ColumnLineageEntryDict


class InheritedDisallowedOutputColumns(SdkBaseModel):
    value: list[str]
    """The list of column names that are disallowed from appearing in query output, inherited from parent tables."""

    column_lineage: list[ColumnLineageEntry] = Field(alias="columnLineage")
    """The lineage information that traces each disallowed output column back to its source in a parent table."""


class InheritedDisallowedOutputColumnsDict(TypedDict):
    value: list[str]
    column_lineage: list[ColumnLineageEntryDict]
