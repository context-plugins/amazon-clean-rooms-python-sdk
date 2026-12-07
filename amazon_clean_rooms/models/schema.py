from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column import Column, ColumnDict
from .enums.analysis_method_aws_clean_rooms_service_operations_api import (
    AnalysisMethodAwsCleanRoomsServiceOperationsApiOrStr,
)
from .enums.analysis_rule_type_aws_clean_rooms_service_operations_api import (
    AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr,
)
from .enums.selected_analysis_method import SelectedAnalysisMethodOrStr
from .enums.type_schema import TypeSchemaOrStr
from .schema_status_detail import SchemaStatusDetail, SchemaStatusDetailDict
from .schema_type_properties import SchemaTypeProperties, SchemaTypePropertiesDict


class Schema(SdkBaseModel):
    columns: list[Column]
    """The columns for the relation that this schema represents."""

    partition_keys: list[Column] = Field(alias="partitionKeys")
    """The partition keys for the dataset underlying this schema."""

    analysis_rule_types: list[AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr] = Field(alias="analysisRuleTypes")
    """The analysis rule types that are associated with the schema. Currently, only one entry is present."""

    analysis_method: Optional[AnalysisMethodAwsCleanRoomsServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="analysisMethod"
    )
    """The analysis method for the schema. DIRECT_QUERY allows SQL queries to be run directly on this table. DIRECT_JOB
    allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs to be run
    directly on this table."""

    selected_analysis_methods: Optional[list[SelectedAnalysisMethodOrStr]] = Field(
        default=UNSET, alias="selectedAnalysisMethods"
    )
    """The selected analysis methods for the schema."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique account ID for the Amazon Web Services account that owns the schema."""

    name: str
    """A name for the schema. The schema relation is referred to by this name when queried by a protected query."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the collaboration that the schema belongs to."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique Amazon Resource Name (ARN) for the collaboration that the schema belongs to."""

    description: str
    """A description for the schema."""

    create_time: str = Field(alias="createTime")
    """The time at which the schema was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the schema was updated."""

    type_: TypeSchemaOrStr = Field(alias="type")
    """The type of schema."""

    schema_status_details: list[SchemaStatusDetail] = Field(alias="schemaStatusDetails")
    """Details about the status of the schema. Currently, only one entry is present."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the schema resource."""

    schema_type_properties: Optional[SchemaTypeProperties] = Field(default=UNSET, alias="schemaTypeProperties")
    """Exactly one member is set."""


class SchemaDict(TypedDict):
    columns: list[ColumnDict]
    partition_keys: list[ColumnDict]
    analysis_rule_types: list[AnalysisRuleTypeAwsCleanRoomsServiceOperationsApiOrStr]
    analysis_method: NotRequired[AnalysisMethodAwsCleanRoomsServiceOperationsApiOrStr]
    selected_analysis_methods: NotRequired[list[SelectedAnalysisMethodOrStr]]
    creator_account_id: str
    name: str
    collaboration_id: str
    collaboration_arn: str
    description: str
    create_time: str
    update_time: str
    type_: TypeSchemaOrStr
    schema_status_details: list[SchemaStatusDetailDict]
    resource_arn: NotRequired[str]
    schema_type_properties: NotRequired[SchemaTypePropertiesDict]
