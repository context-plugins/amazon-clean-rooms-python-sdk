from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_inherited_constraints import (
    IntermediateTableInheritedConstraints,
    IntermediateTableInheritedConstraintsDict,
)


class IntermediateTableActiveVersion(SdkBaseModel):
    version_id: str = Field(alias="versionId")
    """The unique identifier of the active version."""

    analysis_id: str = Field(alias="analysisId")
    """The identifier of the protected query that created this version."""

    analysis_type: Literal["QUERY"] = Field(default="QUERY", alias="analysisType")
    """The type of analysis that created this version."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt this version's data."""

    parameters: Optional[dict[str, str]] = UNSET
    """The runtime parameters that were used when populating this version."""

    inherited_constraints: IntermediateTableInheritedConstraints = Field(alias="inheritedConstraints")
    expiration_time: Optional[str] = Field(default=UNSET, alias="expirationTime")
    """The time when this version expires based on the retention period."""


class IntermediateTableActiveVersionDict(TypedDict):
    version_id: str
    analysis_id: str
    analysis_type: Literal["QUERY"]
    kms_key_arn: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
    inherited_constraints: IntermediateTableInheritedConstraintsDict
    expiration_time: NotRequired[str]
