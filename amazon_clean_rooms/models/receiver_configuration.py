from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_details import ConfigurationDetails, ConfigurationDetailsDict
from .enums.analysis_type_aws_clean_rooms_service_protected_queries_api import (
    AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApiOrStr,
)


class ReceiverConfiguration(SdkBaseModel):
    analysis_type: AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApiOrStr = Field(alias="analysisType")
    """The type of analysis for the protected query. The results of the query can be analyzed directly (DIRECT_ANALYSIS)
    or used as input into additional analyses (ADDITIONAL_ANALYSIS), such as a query that is a seed for a lookalike ML
    model."""

    configuration_details: Optional[ConfigurationDetails] = Field(default=UNSET, alias="configurationDetails")
    """Exactly one member is set."""


class ReceiverConfigurationDict(TypedDict):
    analysis_type: AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApiOrStr
    configuration_details: NotRequired[ConfigurationDetailsDict]
