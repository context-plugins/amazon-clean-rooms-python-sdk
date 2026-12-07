from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_method_schema_summary import AnalysisMethodSchemaSummaryOrStr
from .enums.analysis_rule_type_aws_clean_rooms_service_operations_api import (
    AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr,
)
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .enums.type_schema_summary import TypeSchemaSummaryOrStr


class SchemaSummary(SdkBaseModel):
    name: str
    """The name for the schema object."""

    type_: TypeSchemaSummaryOrStr = Field(alias="type")
    """The type of schema object."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique account ID for the Amazon Web Services account that owns the schema."""

    create_time: str = Field(alias="createTime")
    """The time the schema object was created."""

    update_time: str = Field(alias="updateTime")
    """The time the schema object was last updated."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the collaboration that the schema belongs to."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the collaboration that the schema belongs to."""

    analysis_rule_types: list[AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr] = Field(alias="analysisRuleTypes")
    """The types of analysis rules that are associated with this schema object."""

    analysis_method: Optional[AnalysisMethodSchemaSummaryOrStr] = Field(default=UNSET, alias="analysisMethod")
    """The analysis method for the associated schema. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the schema summary resource."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The selected analysis methods for the schema."""


class SchemaSummaryDict(TypedDict):
    name: str
    type_: TypeSchemaSummaryOrStr
    creator_account_id: str
    create_time: str
    update_time: str
    collaboration_id: str
    collaboration_arn: str
    analysis_rule_types: list[AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr]
    analysis_method: NotRequired[AnalysisMethodSchemaSummaryOrStr]
    resource_arn: NotRequired[str]
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
