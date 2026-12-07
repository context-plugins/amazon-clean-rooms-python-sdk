from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_template_artifact_metadata import AnalysisTemplateArtifactMetadata, AnalysisTemplateArtifactMetadataDict


class AnalysisSourceMetadata(SdkBaseModel):
    """Exactly one member is set."""

    artifacts: Optional[AnalysisTemplateArtifactMetadata] = UNSET


class AnalysisSourceMetadataDict(TypedDict):
    artifacts: NotRequired[AnalysisTemplateArtifactMetadataDict]
