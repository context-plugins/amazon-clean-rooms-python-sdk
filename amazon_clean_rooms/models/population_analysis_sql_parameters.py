from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PopulationAnalysisSqlParameters(SdkBaseModel):
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The SQL query string used to populate the intermediate table."""

    analysis_template_arn: Optional[str] = Field(default=UNSET, alias="analysisTemplateArn")
    """The Amazon Resource Name (ARN) of the analysis template to use for populating the intermediate table."""


class PopulationAnalysisSqlParametersDict(TypedDict):
    query_string: NotRequired[str]
    analysis_template_arn: NotRequired[str]
