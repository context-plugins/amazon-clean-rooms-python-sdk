from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_rule_type_schema_status_detail import AnalysisRuleTypeSchemaStatusDetailOrStr
from .enums.analysis_type import AnalysisTypeOrStr
from .enums.configuration import ConfigurationOrStr
from .enums.status_schema_status_detail import StatusSchemaStatusDetailOrStr
from .schema_status_reason import SchemaStatusReason, SchemaStatusReasonDict


class SchemaStatusDetail(SdkBaseModel):
    status: StatusSchemaStatusDetailOrStr
    """The status of the schema, indicating if it is ready to query."""

    reasons: Optional[list[SchemaStatusReason]] = UNSET
    """The reasons why the schema status is set to its current state."""

    analysis_rule_type: Optional[AnalysisRuleTypeSchemaStatusDetailOrStr] = Field(
        default=UNSET, alias="analysisRuleType"
    )
    """The analysis rule type for which the schema status has been evaluated."""

    configurations: Optional[list[ConfigurationOrStr]] = UNSET
    """The configuration details of the schema analysis rule for the given type."""

    analysis_type: AnalysisTypeOrStr = Field(alias="analysisType")
    """The type of analysis that can be performed on the schema. A schema can have an analysisType of DIRECT_ANALYSIS,
    ADDITIONAL_ANALYSIS_FOR_AUDIENCE_GENERATION, or both."""


class SchemaStatusDetailDict(TypedDict):
    status: StatusSchemaStatusDetailOrStr
    reasons: NotRequired[list[SchemaStatusReasonDict]]
    analysis_rule_type: NotRequired[AnalysisRuleTypeSchemaStatusDetailOrStr]
    configurations: NotRequired[list[ConfigurationOrStr]]
    analysis_type: AnalysisTypeOrStr
