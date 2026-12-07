from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_encryption_metadata import DataEncryptionMetadata, DataEncryptionMetadataDict
from .enums.allowed_result_region import AllowedResultRegionOrStr
from .enums.analytics_engine_variant_uiwegg import AnalyticsEngineVariantUiweggOrStr
from .enums.auto_approved_change_request_type import AutoApprovedChangeRequestTypeOrStr
from .enums.creator_member_ability import CreatorMemberAbilityOrStr
from .enums.job_log_status_collaborations_request import JobLogStatusCollaborationsRequestOrStr
from .enums.query_log_status import QueryLogStatusOrStr
from .member_specification import MemberSpecification, MemberSpecificationDict
from .ml_member_abilities import MlMemberAbilities, MlMemberAbilitiesDict
from .payment_configuration import PaymentConfiguration, PaymentConfigurationDict


class CollaborationsRequest(SdkBaseModel):
    members: list[MemberSpecification]
    """A list of initial members, not including the creator. This list is immutable."""

    name: str
    """The display name for a collaboration."""

    description: Optional[str] = UNSET
    """A description of the collaboration provided by the collaboration owner."""

    creator_member_abilities: list[CreatorMemberAbilityOrStr] = Field(alias="creatorMemberAbilities")
    """The abilities granted to the collaboration creator."""

    creator_ml_member_abilities: Optional[MlMemberAbilities] = Field(default=UNSET, alias="creatorMLMemberAbilities")
    creator_display_name: str = Field(alias="creatorDisplayName")
    """The display name of the collaboration creator."""

    data_encryption_metadata: Optional[DataEncryptionMetadata] = Field(default=UNSET, alias="dataEncryptionMetadata")
    query_log_status: QueryLogStatusOrStr = Field(alias="queryLogStatus")
    """An indicator as to whether query logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch
    Logs. The default value is DISABLED."""

    job_log_status: Optional[JobLogStatusCollaborationsRequestOrStr] = Field(default=UNSET, alias="jobLogStatus")
    """Specifies whether job logs are enabled for this collaboration. When ENABLED, Clean Rooms logs details about jobs
    run within this collaboration; those logs can be viewed in Amazon CloudWatch Logs. The default value is DISABLED."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    creator_payment_configuration: Optional[PaymentConfiguration] = Field(
        default=UNSET, alias="creatorPaymentConfiguration"
    )
    analytics_engine: Optional[AnalyticsEngineVariantUiweggOrStr] = Field(default=UNSET, alias="analyticsEngine")
    """The analytics engine. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be available."""

    auto_approved_change_request_types: Optional[list[AutoApprovedChangeRequestTypeOrStr]] = Field(
        default=UNSET, alias="autoApprovedChangeRequestTypes"
    )
    """The types of change requests that are automatically approved for this collaboration."""

    allowed_result_regions: Optional[list[AllowedResultRegionOrStr]] = Field(
        default=UNSET, alias="allowedResultRegions"
    )
    """The Amazon Web Services Regions where collaboration query results can be stored. When specified, results can only
    be written to these Regions. This parameter enables you to meet your compliance and data governance requirements,
    and implement regional data governance policies."""

    is_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="isMetricsEnabled")
    """An indicator as to whether metrics have been enabled or disabled for the collaboration. When true, collaboration
    members can opt in to Amazon CloudWatch metrics for their membership queries. The default value is false."""


class CollaborationsRequestDict(TypedDict):
    members: list[MemberSpecificationDict]
    name: str
    description: NotRequired[str]
    creator_member_abilities: list[CreatorMemberAbilityOrStr]
    creator_ml_member_abilities: NotRequired[MlMemberAbilitiesDict]
    creator_display_name: str
    data_encryption_metadata: NotRequired[DataEncryptionMetadataDict]
    query_log_status: QueryLogStatusOrStr
    job_log_status: NotRequired[JobLogStatusCollaborationsRequestOrStr]
    tags: NotRequired[dict[str, str]]
    creator_payment_configuration: NotRequired[PaymentConfigurationDict]
    analytics_engine: NotRequired[AnalyticsEngineVariantUiweggOrStr]
    auto_approved_change_request_types: NotRequired[list[AutoApprovedChangeRequestTypeOrStr]]
    allowed_result_regions: NotRequired[list[AllowedResultRegionOrStr]]
    is_metrics_enabled: NotRequired[bool]
