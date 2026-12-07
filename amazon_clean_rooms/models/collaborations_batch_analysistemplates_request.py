from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CollaborationsBatchAnalysistemplatesRequest(SdkBaseModel):
    analysis_template_arns: list[str] = Field(alias="analysisTemplateArns")
    """The Amazon Resource Name (ARN) associated with the analysis template within a collaboration."""


class CollaborationsBatchAnalysistemplatesRequestDict(TypedDict):
    analysis_template_arns: list[str]
