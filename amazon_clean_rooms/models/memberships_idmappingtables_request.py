from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_table_input_reference_config import (
    IdMappingTableInputReferenceConfig,
    IdMappingTableInputReferenceConfigDict,
)


class MembershipsIdmappingtablesRequest(SdkBaseModel):
    name: str
    """A name for the ID mapping table."""

    description: Optional[str] = UNSET
    """A description of the ID mapping table."""

    input_reference_config: IdMappingTableInputReferenceConfig = Field(alias="inputReferenceConfig")
    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services KMS key. This value is used to encrypt the mapping
    table data that is stored by Clean Rooms."""


class MembershipsIdmappingtablesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    input_reference_config: IdMappingTableInputReferenceConfigDict
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
