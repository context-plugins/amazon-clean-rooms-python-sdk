from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_method import AnalysisMethodOrStr
from .enums.analysis_rule_type_variant_urhsjb import AnalysisRuleTypeVariantUrhsjbOrStr
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .enums.table_type import TableTypeOrStr
from .table_reference import TableReference, TableReferenceDict


class ConfiguredTable(SdkBaseModel):
    id: str
    """The unique ID for the configured table."""

    arn: str
    """The unique ARN for the configured table."""

    name: str
    """A name for the configured table."""

    description: Optional[str] = UNSET
    """A description for the configured table."""

    table_reference: TableReference = Field(alias="tableReference")
    """Exactly one member is set."""

    table_type: Optional[TableTypeOrStr] = Field(default=UNSET, alias="tableType")
    """Type of the Configured Table DataSource, example: Glue, Snowflake, Athena, Databricks"""

    create_time: str = Field(alias="createTime")
    """The time the configured table was created."""

    update_time: str = Field(alias="updateTime")
    """The time the configured table was last updated"""

    analysis_rule_types: list[AnalysisRuleTypeVariantUrhsjbOrStr] = Field(alias="analysisRuleTypes")
    """The types of analysis rules associated with this configured table. Currently, only one analysis rule may be
    associated with a configured table."""

    analysis_method: AnalysisMethodOrStr = Field(alias="analysisMethod")
    """The analysis method for the configured table. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    allowed_columns: list[str] = Field(alias="allowedColumns")
    """The columns within the underlying Glue table that can be used within collaborations."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The selected analysis methods for the configured table."""


class ConfiguredTableDict(TypedDict):
    id: str
    arn: str
    name: str
    description: NotRequired[str]
    table_reference: TableReferenceDict
    table_type: NotRequired[TableTypeOrStr]
    create_time: str
    update_time: str
    analysis_rule_types: list[AnalysisRuleTypeVariantUrhsjbOrStr]
    analysis_method: AnalysisMethodOrStr
    allowed_columns: list[str]
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
