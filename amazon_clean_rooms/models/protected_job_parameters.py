from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProtectedJobParameters(SdkBaseModel):
    analysis_template_arn: str = Field(alias="analysisTemplateArn")
    """The ARN of the analysis template."""

    parameters: Optional[dict[str, str]] = UNSET
    """Runtime configuration values passed to the PySpark analysis script. Parameter names and types must match those
    defined in the analysis template."""


class ProtectedJobParametersDict(TypedDict):
    analysis_template_arn: str
    parameters: NotRequired[dict[str, str]]
