from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_template_artifacts import AnalysisTemplateArtifacts, AnalysisTemplateArtifactsDict


class AnalysisSource(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The query text."""

    artifacts: Optional[AnalysisTemplateArtifacts] = UNSET


class AnalysisSourceDict(TypedDict):
    text: NotRequired[str]
    artifacts: NotRequired[AnalysisTemplateArtifactsDict]
