from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analytics_engine_variant_uiwegg import AnalyticsEngineVariantUiweggOrStr


class CollaborationSummary(SdkBaseModel):
    id: str
    """The identifier for the collaboration."""

    arn: str
    """The ARN of the collaboration."""

    name: str
    """A human-readable identifier provided by the collaboration owner. Display names are not unique."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    creator_display_name: str = Field(alias="creatorDisplayName")
    """The display name of the collaboration creator."""

    create_time: str = Field(alias="createTime")
    """The time when the collaboration was created."""

    update_time: str = Field(alias="updateTime")
    """The time the collaboration metadata was last updated."""

    member_status: str = Field(alias="memberStatus")
    """The status of a member in a collaboration."""

    membership_id: Optional[str] = Field(default=UNSET, alias="membershipId")
    """The identifier of a member in a collaboration."""

    membership_arn: Optional[str] = Field(default=UNSET, alias="membershipArn")
    """The ARN of a member in a collaboration."""

    analytics_engine: Optional[AnalyticsEngineVariantUiweggOrStr] = Field(default=UNSET, alias="analyticsEngine")
    """The analytics engine. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be available."""


class CollaborationSummaryDict(TypedDict):
    id: str
    arn: str
    name: str
    creator_account_id: str
    creator_display_name: str
    create_time: str
    update_time: str
    member_status: str
    membership_id: NotRequired[str]
    membership_arn: NotRequired[str]
    analytics_engine: NotRequired[AnalyticsEngineVariantUiweggOrStr]
