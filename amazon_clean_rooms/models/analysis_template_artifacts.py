from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_template_artifact import AnalysisTemplateArtifact, AnalysisTemplateArtifactDict


class AnalysisTemplateArtifacts(SdkBaseModel):
    entry_point: AnalysisTemplateArtifact = Field(alias="entryPoint")
    additional_artifacts: Optional[list[AnalysisTemplateArtifact]] = Field(default=UNSET, alias="additionalArtifacts")
    """Additional artifacts for the analysis template."""

    role_arn: str = Field(alias="roleArn")
    """The role ARN for the analysis template artifacts."""


class AnalysisTemplateArtifactsDict(TypedDict):
    entry_point: AnalysisTemplateArtifactDict
    additional_artifacts: NotRequired[list[AnalysisTemplateArtifactDict]]
    role_arn: str
