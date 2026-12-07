from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OutputColumnThreshold(SdkBaseModel):
    output_column_name: str = Field(alias="outputColumnName")
    """The name of the output column that the override applies to. You can specify each column only once."""

    minimum_identity_count: int = Field(alias="minimumIdentityCount")
    """The minimum number of distinct identities that each query output group must represent for this column. Specify 0
    to exempt the column from the threshold, or a value of 2 or greater to enforce a threshold."""


class OutputColumnThresholdDict(TypedDict):
    output_column_name: str
    minimum_identity_count: int
