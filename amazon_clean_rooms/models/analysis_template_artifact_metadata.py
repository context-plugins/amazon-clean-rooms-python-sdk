from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hash import Hash, HashDict


class AnalysisTemplateArtifactMetadata(SdkBaseModel):
    entry_point_hash: Hash = Field(alias="entryPointHash")
    additional_artifact_hashes: Optional[list[Hash]] = Field(default=UNSET, alias="additionalArtifactHashes")
    """Additional artifact hashes for the analysis template."""


class AnalysisTemplateArtifactMetadataDict(TypedDict):
    entry_point_hash: HashDict
    additional_artifact_hashes: NotRequired[list[HashDict]]
