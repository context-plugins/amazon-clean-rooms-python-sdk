from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_parameter import AnalysisParameter, AnalysisParameterDict
from .analysis_schema import AnalysisSchema, AnalysisSchemaDict
from .analysis_source import AnalysisSource, AnalysisSourceDict
from .enums.format import FormatOrStr
from .error_message_configuration import ErrorMessageConfiguration, ErrorMessageConfigurationDict
from .synthetic_data_parameters import SyntheticDataParameters, SyntheticDataParametersDict


class MembershipsAnalysistemplatesRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the analysis template."""

    name: str
    """The name of the analysis template."""

    format: FormatOrStr
    """The format of the analysis template."""

    source: AnalysisSource
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""

    analysis_parameters: Optional[list[AnalysisParameter]] = Field(default=UNSET, alias="analysisParameters")
    """The parameters of the analysis template."""

    schema_value: Optional[AnalysisSchema] = Field(default=UNSET, alias="schema")
    error_message_configuration: Optional[ErrorMessageConfiguration] = Field(
        default=UNSET, alias="errorMessageConfiguration"
    )
    synthetic_data_parameters: Optional[SyntheticDataParameters] = Field(default=UNSET, alias="syntheticDataParameters")
    """Exactly one member is set."""


class MembershipsAnalysistemplatesRequestDict(TypedDict):
    description: NotRequired[str]
    name: str
    format: FormatOrStr
    source: AnalysisSourceDict
    tags: NotRequired[dict[str, str]]
    analysis_parameters: NotRequired[list[AnalysisParameterDict]]
    schema_value: NotRequired[AnalysisSchemaDict]
    error_message_configuration: NotRequired[ErrorMessageConfigurationDict]
    synthetic_data_parameters: NotRequired[SyntheticDataParametersDict]
