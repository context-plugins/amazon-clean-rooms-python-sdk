from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsConfiguredTableAssociationsRequest(SdkBaseModel):
    name: str
    """The name of the configured table association. This name is used to query the underlying configured table."""

    description: Optional[str] = UNSET
    """A description for the configured table association."""

    configured_table_identifier: str = Field(alias="configuredTableIdentifier")
    """A unique identifier for the configured table to be associated to. Currently accepts a configured table ID."""

    role_arn: str = Field(alias="roleArn")
    """The service will assume this role to access catalog metadata and query the table."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""


class MembershipsConfiguredTableAssociationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    configured_table_identifier: str
    role_arn: str
    tags: NotRequired[dict[str, str]]
