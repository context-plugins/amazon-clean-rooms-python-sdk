from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .membership_model_inference_payment_config import (
    MembershipModelInferencePaymentConfig,
    MembershipModelInferencePaymentConfigDict,
)
from .membership_model_training_payment_config import (
    MembershipModelTrainingPaymentConfig,
    MembershipModelTrainingPaymentConfigDict,
)
from .membership_synthetic_data_generation_payment_config import (
    MembershipSyntheticDataGenerationPaymentConfig,
    MembershipSyntheticDataGenerationPaymentConfigDict,
)


class MembershipMlPaymentConfig(SdkBaseModel):
    model_training: Optional[MembershipModelTrainingPaymentConfig] = Field(default=UNSET, alias="modelTraining")
    model_inference: Optional[MembershipModelInferencePaymentConfig] = Field(default=UNSET, alias="modelInference")
    synthetic_data_generation: Optional[MembershipSyntheticDataGenerationPaymentConfig] = Field(
        default=UNSET, alias="syntheticDataGeneration"
    )


class MembershipMlPaymentConfigDict(TypedDict):
    model_training: NotRequired[MembershipModelTrainingPaymentConfigDict]
    model_inference: NotRequired[MembershipModelInferencePaymentConfigDict]
    synthetic_data_generation: NotRequired[MembershipSyntheticDataGenerationPaymentConfigDict]
