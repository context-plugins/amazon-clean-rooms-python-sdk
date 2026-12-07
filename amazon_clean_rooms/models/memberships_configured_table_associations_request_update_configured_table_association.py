from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation(SdkBaseModel):
    description: Optional[str] = UNSET
    """A new description for the configured table association."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The service will assume this role to access catalog metadata and query the table."""


class MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict(TypedDict):
    description: NotRequired[str]
    role_arn: NotRequired[str]
