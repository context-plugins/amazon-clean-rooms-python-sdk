from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembershipSyntheticDataGenerationPaymentConfig(SdkBaseModel):
    is_responsible: bool = Field(alias="isResponsible")
    """Indicates if this membership is responsible for paying for synthetic data generation."""


class MembershipSyntheticDataGenerationPaymentConfigDict(TypedDict):
    is_responsible: bool
