from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_job_compute_payment_config import (
    MembershipJobComputePaymentConfig,
    MembershipJobComputePaymentConfigDict,
)
from .membership_ml_payment_config import MembershipMlPaymentConfig, MembershipMlPaymentConfigDict
from .membership_query_compute_payment_config import (
    MembershipQueryComputePaymentConfig,
    MembershipQueryComputePaymentConfigDict,
)


class UpdateMembershipPaymentConfiguration(SdkBaseModel):
    query_compute: Optional[MembershipQueryComputePaymentConfig] = Field(default=UNSET, alias="queryCompute")
    machine_learning: Optional[MembershipMlPaymentConfig] = Field(default=UNSET, alias="machineLearning")
    job_compute: Optional[MembershipJobComputePaymentConfig] = Field(default=UNSET, alias="jobCompute")


class UpdateMembershipPaymentConfigurationDict(TypedDict):
    query_compute: NotRequired[MembershipQueryComputePaymentConfigDict]
    machine_learning: NotRequired[MembershipMlPaymentConfigDict]
    job_compute: NotRequired[MembershipJobComputePaymentConfigDict]
