from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analysis_template import AnalysisTemplate, AnalysisTemplateDict


class CreateAnalysisTemplateOutput(SdkBaseModel):
    analysis_template: AnalysisTemplate = Field(alias="analysisTemplate")


class CreateAnalysisTemplateOutputDict(TypedDict):
    analysis_template: AnalysisTemplateDict
