from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_output_configuration import (
    IntermediateTableOutputConfiguration,
    IntermediateTableOutputConfigurationDict,
)
from .receiver_configuration import ReceiverConfiguration, ReceiverConfigurationDict


class ProtectedQuerySummary(SdkBaseModel):
    id: str
    """The unique ID of the protected query."""

    membership_id: str = Field(alias="membershipId")
    """The unique ID for the membership that initiated the protected query."""

    membership_arn: str = Field(alias="membershipArn")
    """The unique ARN for the membership that initiated the protected query."""

    create_time: str = Field(alias="createTime")
    """The time the protected query was created."""

    status: str
    """The status of the protected query."""

    receiver_configurations: list[ReceiverConfiguration] = Field(alias="receiverConfigurations")
    """The receiver configuration."""

    query_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="queryComputePayerAccountId")
    """The account ID of the member that pays for the query compute costs."""

    intermediate_table_configuration: Optional[IntermediateTableOutputConfiguration] = Field(
        default=UNSET, alias="intermediateTableConfiguration"
    )


class ProtectedQuerySummaryDict(TypedDict):
    id: str
    membership_id: str
    membership_arn: str
    create_time: str
    status: str
    receiver_configurations: list[ReceiverConfigurationDict]
    query_compute_payer_account_id: NotRequired[str]
    intermediate_table_configuration: NotRequired[IntermediateTableOutputConfigurationDict]
