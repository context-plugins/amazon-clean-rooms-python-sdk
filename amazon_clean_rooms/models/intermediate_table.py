from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .child_resource import ChildResource, ChildResourceDict
from .enums.analysis_rule_type_without_aggregation import AnalysisRuleTypeWithoutAggregationOrStr
from .enums.status_aws_clean_rooms_service_intermediatetables_api import (
    StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr,
)
from .intermediate_table_active_version import IntermediateTableActiveVersion, IntermediateTableActiveVersionDict
from .intermediate_table_dependency import IntermediateTableDependency, IntermediateTableDependencyDict
from .intermediate_table_schema import IntermediateTableSchema, IntermediateTableSchemaDict
from .population_analysis_configuration import PopulationAnalysisConfiguration, PopulationAnalysisConfigurationDict


class IntermediateTable(SdkBaseModel):
    id: str
    """The unique identifier of the intermediate table."""

    arn: str
    """The Amazon Resource Name (ARN) of the intermediate table."""

    name: str
    """The name of the intermediate table."""

    description: Optional[str] = UNSET
    """The description of the intermediate table."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the membership that contains the intermediate table."""

    membership_id: str = Field(alias="membershipId")
    """The unique identifier of the membership that contains the intermediate table."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The Amazon Resource Name (ARN) of the collaboration that contains the intermediate table."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that contains the intermediate table."""

    child_resources: Optional[list[ChildResource]] = Field(default=UNSET, alias="childResources")
    """The child resources that depend on this intermediate table."""

    create_time: str = Field(alias="createTime")
    """The time the intermediate table was created."""

    update_time: str = Field(alias="updateTime")
    """The time the intermediate table was last updated."""

    status: StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr
    """The current status of the intermediate table."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status of the intermediate table."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the intermediate table data."""

    population_analysis_configuration: PopulationAnalysisConfiguration = Field(alias="populationAnalysisConfiguration")
    """Exactly one member is set."""

    retention_in_days: Optional[int] = Field(default=UNSET, alias="retentionInDays")
    """The number of days that populated data is retained before expiring."""

    table_dependencies: Optional[list[IntermediateTableDependency]] = Field(default=UNSET, alias="tableDependencies")
    """The list of base tables that this intermediate table depends on."""

    intermediate_table_version: Optional[IntermediateTableActiveVersion] = Field(
        default=UNSET, alias="intermediateTableVersion"
    )
    analysis_rule_types: Optional[list[AnalysisRuleTypeWithoutAggregationOrStr]] = Field(
        default=UNSET, alias="analysisRuleTypes"
    )
    """The types of analysis rules associated with the intermediate table."""

    schema_value: Optional[IntermediateTableSchema] = Field(default=UNSET, alias="schema")


class IntermediateTableDict(TypedDict):
    id: str
    arn: str
    name: str
    description: NotRequired[str]
    membership_arn: str
    membership_id: str
    collaboration_arn: str
    collaboration_id: str
    child_resources: NotRequired[list[ChildResourceDict]]
    create_time: str
    update_time: str
    status: StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr
    status_reason: NotRequired[str]
    kms_key_arn: NotRequired[str]
    population_analysis_configuration: PopulationAnalysisConfigurationDict
    retention_in_days: NotRequired[int]
    table_dependencies: NotRequired[list[IntermediateTableDependencyDict]]
    intermediate_table_version: NotRequired[IntermediateTableActiveVersionDict]
    analysis_rule_types: NotRequired[list[AnalysisRuleTypeWithoutAggregationOrStr]]
    schema_value: NotRequired[IntermediateTableSchemaDict]
