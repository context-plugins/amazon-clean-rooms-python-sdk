from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsIdmappingtablesRequestUpdateIdMappingTable(SdkBaseModel):
    description: Optional[str] = UNSET
    """A new description for the ID mapping table."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services KMS key."""


class MembershipsIdmappingtablesRequestUpdateIdMappingTableDict(TypedDict):
    description: NotRequired[str]
    kms_key_arn: NotRequired[str]
