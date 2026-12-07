from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .column_classification_details import ColumnClassificationDetails, ColumnClassificationDetailsDict


class MlSyntheticDataParameters(SdkBaseModel):
    epsilon: float
    """The epsilon value for differential privacy when generating synthetic data. Lower values provide stronger privacy
    guarantees but may reduce data utility."""

    max_membership_inference_attack_score: float = Field(alias="maxMembershipInferenceAttackScore")
    """The maximum acceptable score for membership inference attack vulnerability. Synthetic data generation fails if
    the score for the resulting data exceeds this threshold."""

    column_classification: ColumnClassificationDetails = Field(alias="columnClassification")


class MlSyntheticDataParametersDict(TypedDict):
    epsilon: float
    max_membership_inference_attack_score: float
    column_classification: ColumnClassificationDetailsDict
