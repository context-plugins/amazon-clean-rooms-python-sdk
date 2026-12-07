from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_batch_get_schema_analysis_rule_error import TypeBatchGetSchemaAnalysisRuleErrorOrStr


class BatchGetSchemaAnalysisRuleError(SdkBaseModel):
    name: str
    """An error name for the error."""

    type_: TypeBatchGetSchemaAnalysisRuleErrorOrStr = Field(alias="type")
    """The analysis rule type."""

    code: str
    """An error code for the error."""

    message: str
    """A description of why the call failed."""


class BatchGetSchemaAnalysisRuleErrorDict(TypedDict):
    name: str
    type_: TypeBatchGetSchemaAnalysisRuleErrorOrStr
    code: str
    message: str
