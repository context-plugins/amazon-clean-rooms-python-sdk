from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result_format import ResultFormatOrStr


class ProtectedQueryS3OutputConfiguration(SdkBaseModel):
    result_format: ResultFormatOrStr = Field(alias="resultFormat")
    """Intended file format of the result."""

    bucket: str
    """The S3 bucket to unload the protected query results."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The S3 prefix to unload the protected query results."""

    single_file_output: Optional[bool] = Field(default=UNSET, alias="singleFileOutput")
    """Indicates whether files should be output as a single file (TRUE) or output as multiple files (FALSE). This
    parameter is only supported for analyses with the Spark analytics engine."""


class ProtectedQueryS3OutputConfigurationDict(TypedDict):
    result_format: ResultFormatOrStr
    bucket: str
    key_prefix: NotRequired[str]
    single_file_output: NotRequired[bool]
