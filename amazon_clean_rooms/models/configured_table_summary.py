from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_method_configured_table_summary import AnalysisMethodConfiguredTableSummaryOrStr
from .enums.analysis_rule_type_variant_urhsjb import AnalysisRuleTypeVariantUrhsjbOrStr
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .enums.table_type import TableTypeOrStr


class ConfiguredTableSummary(SdkBaseModel):
    id: str
    """The unique ID of the configured table."""

    arn: str
    """The unique ARN of the configured table."""

    name: str
    """The name of the configured table."""

    table_type: Optional[TableTypeOrStr] = Field(default=UNSET, alias="tableType")
    """Type of the Configured Table DataSource, example: Glue, Snowflake, Athena, Databricks"""

    create_time: str = Field(alias="createTime")
    """The time the configured table was created."""

    update_time: str = Field(alias="updateTime")
    """The time the configured table was last updated."""

    analysis_rule_types: list[AnalysisRuleTypeVariantUrhsjbOrStr] = Field(alias="analysisRuleTypes")
    """The types of analysis rules associated with this configured table."""

    analysis_method: AnalysisMethodConfiguredTableSummaryOrStr = Field(alias="analysisMethod")
    """The analysis method for the configured tables. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The selected analysis methods for the configured table summary."""


class ConfiguredTableSummaryDict(TypedDict):
    id: str
    arn: str
    name: str
    table_type: NotRequired[TableTypeOrStr]
    create_time: str
    update_time: str
    analysis_rule_types: list[AnalysisRuleTypeVariantUrhsjbOrStr]
    analysis_method: AnalysisMethodConfiguredTableSummaryOrStr
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
