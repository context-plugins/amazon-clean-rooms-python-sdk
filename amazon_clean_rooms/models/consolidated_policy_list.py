from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_analyses_consolidated_policy_list import AdditionalAnalysesConsolidatedPolicyListOrStr


class ConsolidatedPolicyList(SdkBaseModel):
    join_columns: list[str] = Field(alias="joinColumns")
    """The columns to join on."""

    allowed_join_operators: Optional[list[str]] = Field(default=UNSET, alias="allowedJoinOperators")
    """The allowed join operators in the consolidated policy list."""

    list_columns: list[str] = Field(alias="listColumns")
    """The columns in the consolidated policy list."""

    additional_analyses: Optional[AdditionalAnalysesConsolidatedPolicyListOrStr] = Field(
        default=UNSET, alias="additionalAnalyses"
    )
    """Additional analyses for the consolidated policy list."""

    allowed_result_receivers: Optional[list[str]] = Field(default=UNSET, alias="allowedResultReceivers")
    """The allowed result receivers."""

    allowed_additional_analyses: Optional[list[str]] = Field(default=UNSET, alias="allowedAdditionalAnalyses")
    """The additional analyses allowed by the consolidated policy list."""


class ConsolidatedPolicyListDict(TypedDict):
    join_columns: list[str]
    allowed_join_operators: NotRequired[list[str]]
    list_columns: list[str]
    additional_analyses: NotRequired[AdditionalAnalysesConsolidatedPolicyListOrStr]
    allowed_result_receivers: NotRequired[list[str]]
    allowed_additional_analyses: NotRequired[list[str]]
