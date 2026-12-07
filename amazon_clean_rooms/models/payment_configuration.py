from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_compute_payment_config import JobComputePaymentConfig, JobComputePaymentConfigDict
from .ml_payment_config import MlPaymentConfig, MlPaymentConfigDict
from .query_compute_payment_config import QueryComputePaymentConfig, QueryComputePaymentConfigDict


class PaymentConfiguration(SdkBaseModel):
    query_compute: QueryComputePaymentConfig = Field(alias="queryCompute")
    machine_learning: Optional[MlPaymentConfig] = Field(default=UNSET, alias="machineLearning")
    job_compute: Optional[JobComputePaymentConfig] = Field(default=UNSET, alias="jobCompute")


class PaymentConfigurationDict(TypedDict):
    query_compute: QueryComputePaymentConfigDict
    machine_learning: NotRequired[MlPaymentConfigDict]
    job_compute: NotRequired[JobComputePaymentConfigDict]
