from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SyntheticDataGenerationPaymentConfig(SdkBaseModel):
    is_responsible: bool = Field(alias="isResponsible")
    """Indicates who is responsible for paying for synthetic data generation."""


class SyntheticDataGenerationPaymentConfigDict(TypedDict):
    is_responsible: bool
