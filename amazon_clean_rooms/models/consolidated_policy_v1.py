from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consolidated_policy_aggregation import ConsolidatedPolicyAggregation, ConsolidatedPolicyAggregationDict
from .consolidated_policy_custom import ConsolidatedPolicyCustom, ConsolidatedPolicyCustomDict
from .consolidated_policy_list import ConsolidatedPolicyList, ConsolidatedPolicyListDict


class ConsolidatedPolicyV1(SdkBaseModel):
    """Exactly one member is set."""

    list_: Optional[ConsolidatedPolicyList] = Field(default=UNSET, alias="list")
    aggregation: Optional[ConsolidatedPolicyAggregation] = UNSET
    custom: Optional[ConsolidatedPolicyCustom] = UNSET


class ConsolidatedPolicyV1Dict(TypedDict):
    list_: NotRequired[ConsolidatedPolicyListDict]
    aggregation: NotRequired[ConsolidatedPolicyAggregationDict]
    custom: NotRequired[ConsolidatedPolicyCustomDict]
