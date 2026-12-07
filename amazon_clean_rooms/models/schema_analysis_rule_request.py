from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_schema_analysis_rule_request import TypeSchemaAnalysisRuleRequestOrStr


class SchemaAnalysisRuleRequest(SdkBaseModel):
    name: str
    """The name of the analysis rule schema that you are requesting."""

    type_: TypeSchemaAnalysisRuleRequestOrStr = Field(alias="type")
    """The type of analysis rule schema that you are requesting."""


class SchemaAnalysisRuleRequestDict(TypedDict):
    name: str
    type_: TypeSchemaAnalysisRuleRequestOrStr
