from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetCollaborationAnalysisTemplateError(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the analysis template."""

    code: str
    """An error code for the error."""

    message: str
    """A description of why the call failed."""


class BatchGetCollaborationAnalysisTemplateErrorDict(TypedDict):
    arn: str
    code: str
    message: str
