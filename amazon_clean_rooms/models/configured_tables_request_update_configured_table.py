from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_method import AnalysisMethodOrStr
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .table_reference import TableReference, TableReferenceDict


class ConfiguredTablesRequestUpdateConfiguredTable(SdkBaseModel):
    name: Optional[str] = UNSET
    """A new name for the configured table."""

    description: Optional[str] = UNSET
    """A new description for the configured table."""

    table_reference: Optional[TableReference] = Field(default=UNSET, alias="tableReference")
    """Exactly one member is set."""

    allowed_columns: Optional[list[str]] = Field(default=UNSET, alias="allowedColumns")
    """The columns of the underlying table that can be used by collaborations or analysis rules."""

    analysis_method: Optional[AnalysisMethodOrStr] = Field(default=UNSET, alias="analysisMethod")
    """The analysis method for the configured table. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The selected analysis methods for the table configuration update."""


class ConfiguredTablesRequestUpdateConfiguredTableDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    table_reference: NotRequired[TableReferenceDict]
    allowed_columns: NotRequired[list[str]]
    analysis_method: NotRequired[AnalysisMethodOrStr]
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
