from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .child_resource import ChildResource, ChildResourceDict
from .enums.analysis_rule_type_variant_urhsjb import AnalysisRuleTypeVariantUrhsjbOrStr


class ConfiguredTableAssociation(SdkBaseModel):
    arn: str
    """The unique ARN for the configured table association."""

    id: str
    """The unique ID for the configured table association."""

    configured_table_id: str = Field(alias="configuredTableId")
    """The unique ID for the configured table that the association refers to."""

    configured_table_arn: str = Field(alias="configuredTableArn")
    """The unique ARN for the configured table that the association refers to."""

    membership_id: str = Field(alias="membershipId")
    """The unique ID for the membership this configured table association belongs to."""

    membership_arn: str = Field(alias="membershipArn")
    """The unique ARN for the membership this configured table association belongs to."""

    role_arn: str = Field(alias="roleArn")
    """The service will assume this role to access catalog metadata and query the table."""

    name: str
    """The name of the configured table association, in lowercase. The table is identified by this name when running
    protected queries against the underlying data."""

    description: Optional[str] = UNSET
    """A description of the configured table association."""

    analysis_rule_types: Optional[list[AnalysisRuleTypeVariantUrhsjbOrStr]] = Field(
        default=UNSET, alias="analysisRuleTypes"
    )
    """The analysis rule types for the configured table association."""

    create_time: str = Field(alias="createTime")
    """The time the configured table association was created."""

    update_time: str = Field(alias="updateTime")
    """The time the configured table association was last updated."""

    child_resources: Optional[list[ChildResource]] = Field(default=UNSET, alias="childResources")
    """The child resources that depend on this configured table association."""


class ConfiguredTableAssociationDict(TypedDict):
    arn: str
    id: str
    configured_table_id: str
    configured_table_arn: str
    membership_id: str
    membership_arn: str
    role_arn: str
    name: str
    description: NotRequired[str]
    analysis_rule_types: NotRequired[list[AnalysisRuleTypeVariantUrhsjbOrStr]]
    create_time: str
    update_time: str
    child_resources: NotRequired[list[ChildResourceDict]]
