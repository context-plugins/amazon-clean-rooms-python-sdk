from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result_format_protected_job_s3_output_configuration_input import (
    ResultFormatProtectedJobS3OutputConfigurationInputOrStr,
)


class ProtectedJobS3OutputConfigurationInput(SdkBaseModel):
    result_format: Optional[ResultFormatProtectedJobS3OutputConfigurationInputOrStr] = Field(
        default=UNSET, alias="resultFormat"
    )
    """The file format of the protected job results. If you don't specify a format, results are written as CSV."""

    bucket: str
    """The S3 bucket for job output."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The S3 prefix to unload the protected job results."""


class ProtectedJobS3OutputConfigurationInputDict(TypedDict):
    result_format: NotRequired[ResultFormatProtectedJobS3OutputConfigurationInputOrStr]
    bucket: str
    key_prefix: NotRequired[str]
