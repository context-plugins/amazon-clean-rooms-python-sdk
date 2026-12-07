from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProtectedQuerySqlParameters(SdkBaseModel):
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string to be submitted."""

    analysis_template_arn: Optional[str] = Field(default=UNSET, alias="analysisTemplateArn")
    """The Amazon Resource Name (ARN) associated with the analysis template within a collaboration."""

    parameters: Optional[dict[str, str]] = UNSET
    """The protected query SQL parameters."""


class ProtectedQuerySqlParametersDict(TypedDict):
    query_string: NotRequired[str]
    analysis_template_arn: NotRequired[str]
    parameters: NotRequired[dict[str, str]]
