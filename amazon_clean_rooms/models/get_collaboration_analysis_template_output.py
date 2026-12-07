from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration_analysis_template import CollaborationAnalysisTemplate, CollaborationAnalysisTemplateDict


class GetCollaborationAnalysisTemplateOutput(SdkBaseModel):
    collaboration_analysis_template: CollaborationAnalysisTemplate = Field(alias="collaborationAnalysisTemplate")


class GetCollaborationAnalysisTemplateOutputDict(TypedDict):
    collaboration_analysis_template: CollaborationAnalysisTemplateDict
