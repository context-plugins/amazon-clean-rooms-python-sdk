from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnalysisLogExportError(SdkBaseModel):
    code: str
    """The error code for the analysis log export."""

    message: str
    """The message for the analysis log export error."""


class AnalysisLogExportErrorDict(TypedDict):
    code: str
    message: str
