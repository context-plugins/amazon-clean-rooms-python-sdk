from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_method_configured_tables_request import AnalysisMethodConfiguredTablesRequestOrStr
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .table_reference import TableReference, TableReferenceDict


class ConfiguredTablesRequest(SdkBaseModel):
    name: str
    """The name of the configured table."""

    description: Optional[str] = UNSET
    """A description for the configured table."""

    table_reference: TableReference = Field(alias="tableReference")
    """Exactly one member is set."""

    allowed_columns: list[str] = Field(alias="allowedColumns")
    """The columns of the underlying table that can be used by collaborations or analysis rules."""

    analysis_method: AnalysisMethodConfiguredTablesRequestOrStr = Field(alias="analysisMethod")
    """The analysis method allowed for the configured tables. DIRECT_QUERY allows SQL queries to be run directly on this
    table. DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark
    jobs to be run directly on this table."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The analysis methods to enable for the configured table. When configured, you must specify at least two analysis
    methods."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""


class ConfiguredTablesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    table_reference: TableReferenceDict
    allowed_columns: list[str]
    analysis_method: AnalysisMethodConfiguredTablesRequestOrStr
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
    tags: NotRequired[dict[str, str]]
