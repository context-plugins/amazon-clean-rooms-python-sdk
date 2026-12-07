from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_inference_payment_config import ModelInferencePaymentConfig, ModelInferencePaymentConfigDict
from .model_training_payment_config import ModelTrainingPaymentConfig, ModelTrainingPaymentConfigDict
from .synthetic_data_generation_payment_config import (
    SyntheticDataGenerationPaymentConfig,
    SyntheticDataGenerationPaymentConfigDict,
)


class MlPaymentConfig(SdkBaseModel):
    model_training: Optional[ModelTrainingPaymentConfig] = Field(default=UNSET, alias="modelTraining")
    model_inference: Optional[ModelInferencePaymentConfig] = Field(default=UNSET, alias="modelInference")
    synthetic_data_generation: Optional[SyntheticDataGenerationPaymentConfig] = Field(
        default=UNSET, alias="syntheticDataGeneration"
    )


class MlPaymentConfigDict(TypedDict):
    model_training: NotRequired[ModelTrainingPaymentConfigDict]
    model_inference: NotRequired[ModelInferencePaymentConfigDict]
    synthetic_data_generation: NotRequired[SyntheticDataGenerationPaymentConfigDict]
