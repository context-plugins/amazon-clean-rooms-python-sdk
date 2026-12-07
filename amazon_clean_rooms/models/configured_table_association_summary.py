from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_rule_type_variant_urhsjb import AnalysisRuleTypeVariantUrhsjbOrStr


class ConfiguredTableAssociationSummary(SdkBaseModel):
    configured_table_id: str = Field(alias="configuredTableId")
    """The unique configured table ID that this configured table association refers to."""

    membership_id: str = Field(alias="membershipId")
    """The unique ID for the membership that the configured table association belongs to."""

    membership_arn: str = Field(alias="membershipArn")
    """The unique ARN for the membership that the configured table association belongs to."""

    name: str
    """The name of the configured table association. The table is identified by this name when running Protected Queries
    against the underlying data."""

    create_time: str = Field(alias="createTime")
    """The time the configured table association was created."""

    update_time: str = Field(alias="updateTime")
    """The time the configured table association was last updated."""

    id: str
    """The unique ID for the configured table association."""

    arn: str
    """The unique ARN for the configured table association."""

    analysis_rule_types: Optional[list[AnalysisRuleTypeVariantUrhsjbOrStr]] = Field(
        default=UNSET, alias="analysisRuleTypes"
    )
    """The analysis rule types that are associated with the configured table associations in this summary."""


class ConfiguredTableAssociationSummaryDict(TypedDict):
    configured_table_id: str
    membership_id: str
    membership_arn: str
    name: str
    create_time: str
    update_time: str
    id: str
    arn: str
    analysis_rule_types: NotRequired[list[AnalysisRuleTypeVariantUrhsjbOrStr]]
