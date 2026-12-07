from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_encryption_metadata import DataEncryptionMetadata, DataEncryptionMetadataDict
from .enums.allowed_result_region import AllowedResultRegionOrStr
from .enums.analytics_engine import AnalyticsEngineOrStr
from .enums.auto_approved_change_type import AutoApprovedChangeTypeOrStr
from .enums.job_log_status import JobLogStatusOrStr
from .enums.query_log_status import QueryLogStatusOrStr


class Collaboration(SdkBaseModel):
    id: str
    """The unique ID for the collaboration."""

    arn: str
    """The unique ARN for the collaboration."""

    name: str
    """A human-readable identifier provided by the collaboration owner. Display names are not unique."""

    description: Optional[str] = UNSET
    """A description of the collaboration provided by the collaboration owner."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    creator_display_name: str = Field(alias="creatorDisplayName")
    """A display name of the collaboration creator."""

    create_time: str = Field(alias="createTime")
    """The time when the collaboration was created."""

    update_time: str = Field(alias="updateTime")
    """The time the collaboration metadata was last updated."""

    member_status: str = Field(alias="memberStatus")
    """The status of a member in a collaboration."""

    membership_id: Optional[str] = Field(default=UNSET, alias="membershipId")
    """The unique ID for your membership within the collaboration."""

    membership_arn: Optional[str] = Field(default=UNSET, alias="membershipArn")
    """The unique ARN for your membership within the collaboration."""

    data_encryption_metadata: Optional[DataEncryptionMetadata] = Field(default=UNSET, alias="dataEncryptionMetadata")
    query_log_status: QueryLogStatusOrStr = Field(alias="queryLogStatus")
    """An indicator as to whether query logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch
    Logs. The default value is DISABLED."""

    job_log_status: Optional[JobLogStatusOrStr] = Field(default=UNSET, alias="jobLogStatus")
    """An indicator as to whether job logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs.
    The default value is DISABLED."""

    analytics_engine: Optional[AnalyticsEngineOrStr] = Field(default=UNSET, alias="analyticsEngine")
    """The analytics engine for the collaboration. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be
    available."""

    auto_approved_change_types: Optional[list[AutoApprovedChangeTypeOrStr]] = Field(
        default=UNSET, alias="autoApprovedChangeTypes"
    )
    """The types of change requests that are automatically approved for this collaboration."""

    allowed_result_regions: Optional[list[AllowedResultRegionOrStr]] = Field(
        default=UNSET, alias="allowedResultRegions"
    )
    """The Amazon Web Services Regions where collaboration query results can be stored. Returns the list of Region
    identifiers that were specified when the collaboration was created. This list is used to enforce regional storage
    policies and compliance requirements."""

    is_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="isMetricsEnabled")
    """An indicator as to whether metrics are enabled for the collaboration. When true, collaboration members can opt in
    to Amazon CloudWatch metrics for their membership queries."""


class CollaborationDict(TypedDict):
    id: str
    arn: str
    name: str
    description: NotRequired[str]
    creator_account_id: str
    creator_display_name: str
    create_time: str
    update_time: str
    member_status: str
    membership_id: NotRequired[str]
    membership_arn: NotRequired[str]
    data_encryption_metadata: NotRequired[DataEncryptionMetadataDict]
    query_log_status: QueryLogStatusOrStr
    job_log_status: NotRequired[JobLogStatusOrStr]
    analytics_engine: NotRequired[AnalyticsEngineOrStr]
    auto_approved_change_types: NotRequired[list[AutoApprovedChangeTypeOrStr]]
    allowed_result_regions: NotRequired[list[AllowedResultRegionOrStr]]
    is_metrics_enabled: NotRequired[bool]
