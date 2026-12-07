from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisLogExportS3OutputConfiguration(SdkBaseModel):
    bucket: str
    """The S3 bucket that the exported analysis logs are written to. The bucket must be in the same Amazon Web Services
    Region as the collaboration."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The S3 key prefix under which the exported analysis logs are written. Only one export can be in progress at a
    time for a given query and destination. To export the same query twice at once, use a different key prefix for the
    second export."""


class AnalysisLogExportS3OutputConfigurationDict(TypedDict):
    bucket: str
    key_prefix: NotRequired[str]
