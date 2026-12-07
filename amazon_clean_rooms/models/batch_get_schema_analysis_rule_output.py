from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_rule_aws_clean_rooms_service_operations_api import (
    AnalysisRuleAwsCleanRoomsServiceOperationsApi,
    AnalysisRuleAwsCleanRoomsServiceOperationsApiDict,
)
from .batch_get_schema_analysis_rule_error import BatchGetSchemaAnalysisRuleError, BatchGetSchemaAnalysisRuleErrorDict


class BatchGetSchemaAnalysisRuleOutput(SdkBaseModel):
    analysis_rules: list[AnalysisRuleAwsCleanRoomsServiceOperationsApi] = Field(alias="analysisRules")
    """The retrieved list of analysis rules."""

    errors: list[BatchGetSchemaAnalysisRuleError]
    """Error reasons for schemas that could not be retrieved. One error is returned for every schema that could not be
    retrieved."""


class BatchGetSchemaAnalysisRuleOutputDict(TypedDict):
    analysis_rules: list[AnalysisRuleAwsCleanRoomsServiceOperationsApiDict]
    errors: list[BatchGetSchemaAnalysisRuleErrorDict]
