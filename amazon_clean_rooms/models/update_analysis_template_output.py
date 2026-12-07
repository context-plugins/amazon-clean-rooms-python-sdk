from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_template import AnalysisTemplate, AnalysisTemplateDict


class UpdateAnalysisTemplateOutput(SdkBaseModel):
    analysis_template: AnalysisTemplate = Field(alias="analysisTemplate")


class UpdateAnalysisTemplateOutputDict(TypedDict):
    analysis_template: AnalysisTemplateDict
