from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModelTrainingPaymentConfig(SdkBaseModel):
    is_responsible: bool = Field(alias="isResponsible")
    """Indicates whether the collaboration creator has configured the collaboration member to pay for model training
    costs (TRUE) or has not configured the collaboration member to pay for model training costs (FALSE). One or more
    members can be configured as payer candidates for model training costs. If the collaboration creator hasn't
    specified anyone as the member paying for model training costs, then the member who can query is the default
    payer."""


class ModelTrainingPaymentConfigDict(TypedDict):
    is_responsible: bool
