from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_rule_type_without_aggregation import AnalysisRuleTypeWithoutAggregationOrStr
from .enums.status_aws_clean_rooms_service_intermediatetables_api import (
    StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr,
)


class IntermediateTableSummary(SdkBaseModel):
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

    create_time: str = Field(alias="createTime")
    """The time the intermediate table was created."""

    update_time: str = Field(alias="updateTime")
    """The time the intermediate table was last updated."""

    status: StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr
    """The current status of the intermediate table."""

    retention_in_days: Optional[int] = Field(default=UNSET, alias="retentionInDays")
    """The number of days that populated data is retained before expiring."""

    analysis_rule_types: Optional[list[AnalysisRuleTypeWithoutAggregationOrStr]] = Field(
        default=UNSET, alias="analysisRuleTypes"
    )
    """The types of analysis rules associated with the intermediate table."""


class IntermediateTableSummaryDict(TypedDict):
    id: str
    arn: str
    name: str
    description: NotRequired[str]
    membership_arn: str
    membership_id: str
    collaboration_arn: str
    collaboration_id: str
    create_time: str
    update_time: str
    status: StatusAwsCleanRoomsServiceIntermediatetablesApiOrStr
    retention_in_days: NotRequired[int]
    analysis_rule_types: NotRequired[list[AnalysisRuleTypeWithoutAggregationOrStr]]
