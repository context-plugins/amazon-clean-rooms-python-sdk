from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_collaboration_analysis_template_error import (
    BatchGetCollaborationAnalysisTemplateError,
    BatchGetCollaborationAnalysisTemplateErrorDict,
)
from .collaboration_analysis_template import CollaborationAnalysisTemplate, CollaborationAnalysisTemplateDict


class BatchGetCollaborationAnalysisTemplateOutput(SdkBaseModel):
    collaboration_analysis_templates: list[CollaborationAnalysisTemplate] = Field(
        alias="collaborationAnalysisTemplates"
    )
    """The retrieved list of analysis templates within a collaboration."""

    errors: list[BatchGetCollaborationAnalysisTemplateError]
    """Error reasons for collaboration analysis templates that could not be retrieved. One error is returned for every
    collaboration analysis template that could not be retrieved."""


class BatchGetCollaborationAnalysisTemplateOutputDict(TypedDict):
    collaboration_analysis_templates: list[CollaborationAnalysisTemplateDict]
    errors: list[BatchGetCollaborationAnalysisTemplateErrorDict]
