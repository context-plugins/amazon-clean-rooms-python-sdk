from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class AnalysisTemplateArtifact(SdkBaseModel):
    location: S3Location


class AnalysisTemplateArtifactDict(TypedDict):
    location: S3LocationDict
