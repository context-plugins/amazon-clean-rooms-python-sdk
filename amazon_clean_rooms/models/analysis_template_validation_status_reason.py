from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnalysisTemplateValidationStatusReason(SdkBaseModel):
    message: str
    """The validation message."""


class AnalysisTemplateValidationStatusReasonDict(TypedDict):
    message: str
