from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_column import IntermediateTableColumn, IntermediateTableColumnDict


class MembershipsIntermediateTablesRequestUpdateIntermediateTable(SdkBaseModel):
    description: Optional[str] = UNSET
    """A new description for the intermediate table."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed KMS key to use for encrypting future population data."""

    columns: Optional[list[IntermediateTableColumn]] = UNSET
    """The list of columns with updated type definitions. Only the type of existing columns can be updated."""


class MembershipsIntermediateTablesRequestUpdateIntermediateTableDict(TypedDict):
    description: NotRequired[str]
    kms_key_arn: NotRequired[str]
    columns: NotRequired[list[IntermediateTableColumnDict]]
