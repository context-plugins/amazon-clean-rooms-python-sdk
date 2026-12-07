from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_intermediate_table_version_summary import StatusIntermediateTableVersionSummaryOrStr


class IntermediateTableVersionSummary(SdkBaseModel):
    version_id: str = Field(alias="versionId")
    """The unique identifier of the version."""

    table_id: str = Field(alias="tableId")
    """The unique identifier of the intermediate table that this version belongs to."""

    create_time: str = Field(alias="createTime")
    """The time the version was created."""

    analysis_id: str = Field(alias="analysisId")
    """The identifier of the protected query that created this version."""

    status: StatusIntermediateTableVersionSummaryOrStr
    """The status of the version."""

    analysis_type: Literal["QUERY"] = Field(default="QUERY", alias="analysisType")
    """The type of analysis that created this version."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt this version's data."""

    expiration_time: Optional[str] = Field(default=UNSET, alias="expirationTime")
    """The time when this version expires based on the retention period."""


class IntermediateTableVersionSummaryDict(TypedDict):
    version_id: str
    table_id: str
    create_time: str
    analysis_id: str
    status: StatusIntermediateTableVersionSummaryOrStr
    analysis_type: Literal["QUERY"]
    kms_key_arn: NotRequired[str]
    expiration_time: NotRequired[str]
