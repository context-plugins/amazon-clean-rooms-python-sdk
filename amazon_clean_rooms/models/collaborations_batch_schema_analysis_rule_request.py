from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schema_analysis_rule_request import SchemaAnalysisRuleRequest, SchemaAnalysisRuleRequestDict


class CollaborationsBatchSchemaAnalysisRuleRequest(SdkBaseModel):
    schema_analysis_rule_requests: list[SchemaAnalysisRuleRequest] = Field(alias="schemaAnalysisRuleRequests")
    """The information that's necessary to retrieve a schema analysis rule."""


class CollaborationsBatchSchemaAnalysisRuleRequestDict(TypedDict):
    schema_analysis_rule_requests: list[SchemaAnalysisRuleRequestDict]
