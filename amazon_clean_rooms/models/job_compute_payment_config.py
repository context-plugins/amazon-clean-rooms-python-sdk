from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobComputePaymentConfig(SdkBaseModel):
    is_responsible: bool = Field(alias="isResponsible")
    """Indicates whether the collaboration creator has configured the collaboration member to pay for query and job
    compute costs (TRUE) or has not configured the collaboration member to pay for query and job compute costs (FALSE).
    One or more members can be configured as payer candidates for query and job compute costs. An error is returned if
    the collaboration creator sets a FALSE value for the member who can run queries and jobs."""


class JobComputePaymentConfigDict(TypedDict):
    is_responsible: bool
