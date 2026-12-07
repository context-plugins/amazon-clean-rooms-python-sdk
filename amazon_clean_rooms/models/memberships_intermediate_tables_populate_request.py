from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_compute_configuration import (
    IntermediateTableComputeConfiguration,
    IntermediateTableComputeConfigurationDict,
)


class MembershipsIntermediateTablesPopulateRequest(SdkBaseModel):
    parameters: Optional[dict[str, str]] = UNSET
    """The runtime parameter values that override the defaults in the stored query."""

    compute_configuration: Optional[IntermediateTableComputeConfiguration] = Field(
        default=UNSET, alias="computeConfiguration"
    )
    """Exactly one member is set."""

    analysis_payer_account_id: Optional[str] = Field(default=UNSET, alias="analysisPayerAccountId")
    """The account ID of the member that pays for the analysis compute costs."""


class MembershipsIntermediateTablesPopulateRequestDict(TypedDict):
    parameters: NotRequired[dict[str, str]]
    compute_configuration: NotRequired[IntermediateTableComputeConfigurationDict]
    analysis_payer_account_id: NotRequired[str]
