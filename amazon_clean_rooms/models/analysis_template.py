from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_parameter import AnalysisParameter, AnalysisParameterDict
from .analysis_schema import AnalysisSchema, AnalysisSchemaDict
from .analysis_source import AnalysisSource, AnalysisSourceDict
from .analysis_source_metadata import AnalysisSourceMetadata, AnalysisSourceMetadataDict
from .analysis_template_validation_status_detail import (
    AnalysisTemplateValidationStatusDetail,
    AnalysisTemplateValidationStatusDetailDict,
)
from .enums.format import FormatOrStr
from .error_message_configuration import ErrorMessageConfiguration, ErrorMessageConfigurationDict
from .synthetic_data_parameters import SyntheticDataParameters, SyntheticDataParametersDict


class AnalysisTemplate(SdkBaseModel):
    id: str
    """The identifier for the analysis template."""

    arn: str
    """The Amazon Resource Name (ARN) of the analysis template."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique ID for the associated collaboration of the analysis template."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the analysis template’s associated collaboration."""

    membership_id: str = Field(alias="membershipId")
    """The identifier of a member who created the analysis template."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the member who created the analysis template."""

    description: Optional[str] = UNSET
    """The description of the analysis template."""

    name: str
    """The name of the analysis template."""

    create_time: str = Field(alias="createTime")
    """The time that the analysis template was created."""

    update_time: str = Field(alias="updateTime")
    """The time that the analysis template was last updated."""

    schema_value: AnalysisSchema = Field(alias="schema")
    format: FormatOrStr
    """The format of the analysis template."""

    source: AnalysisSource
    """Exactly one member is set."""

    source_metadata: Optional[AnalysisSourceMetadata] = Field(default=UNSET, alias="sourceMetadata")
    """Exactly one member is set."""

    analysis_parameters: Optional[list[AnalysisParameter]] = Field(default=UNSET, alias="analysisParameters")
    """The parameters of the analysis template."""

    validations: Optional[list[AnalysisTemplateValidationStatusDetail]] = UNSET
    """Information about the validations performed on the analysis template."""

    error_message_configuration: Optional[ErrorMessageConfiguration] = Field(
        default=UNSET, alias="errorMessageConfiguration"
    )
    synthetic_data_parameters: Optional[SyntheticDataParameters] = Field(default=UNSET, alias="syntheticDataParameters")
    """Exactly one member is set."""


class AnalysisTemplateDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    membership_id: str
    membership_arn: str
    description: NotRequired[str]
    name: str
    create_time: str
    update_time: str
    schema_value: AnalysisSchemaDict
    format: FormatOrStr
    source: AnalysisSourceDict
    source_metadata: NotRequired[AnalysisSourceMetadataDict]
    analysis_parameters: NotRequired[list[AnalysisParameterDict]]
    validations: NotRequired[list[AnalysisTemplateValidationStatusDetailDict]]
    error_message_configuration: NotRequired[ErrorMessageConfigurationDict]
    synthetic_data_parameters: NotRequired[SyntheticDataParametersDict]
