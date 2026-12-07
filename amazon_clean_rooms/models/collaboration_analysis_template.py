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
from .enums.format_collaboration_analysis_template import FormatCollaborationAnalysisTemplateOrStr
from .error_message_configuration import ErrorMessageConfiguration, ErrorMessageConfigurationDict
from .synthetic_data_parameters import SyntheticDataParameters, SyntheticDataParametersDict


class CollaborationAnalysisTemplate(SdkBaseModel):
    id: str
    """The identifier of the analysis template."""

    arn: str
    """The Amazon Resource Name (ARN) of the analysis template."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration
    ID."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the analysis template’s associated collaboration."""

    description: Optional[str] = UNSET
    """The description of the analysis template."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    name: str
    """The name of the analysis template."""

    create_time: str = Field(alias="createTime")
    """The time that the analysis template within a collaboration was created."""

    update_time: str = Field(alias="updateTime")
    """The time that the analysis template in the collaboration was last updated."""

    schema_value: AnalysisSchema = Field(alias="schema")
    format: FormatCollaborationAnalysisTemplateOrStr
    """The format of the analysis template in the collaboration."""

    source: Optional[AnalysisSource] = UNSET
    """Exactly one member is set."""

    source_metadata: Optional[AnalysisSourceMetadata] = Field(default=UNSET, alias="sourceMetadata")
    """Exactly one member is set."""

    analysis_parameters: Optional[list[AnalysisParameter]] = Field(default=UNSET, alias="analysisParameters")
    """The analysis parameters that have been specified in the analysis template."""

    validations: Optional[list[AnalysisTemplateValidationStatusDetail]] = UNSET
    """The validations that were performed."""

    error_message_configuration: Optional[ErrorMessageConfiguration] = Field(
        default=UNSET, alias="errorMessageConfiguration"
    )
    synthetic_data_parameters: Optional[SyntheticDataParameters] = Field(default=UNSET, alias="syntheticDataParameters")
    """Exactly one member is set."""


class CollaborationAnalysisTemplateDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    description: NotRequired[str]
    creator_account_id: str
    name: str
    create_time: str
    update_time: str
    schema_value: AnalysisSchemaDict
    format: FormatCollaborationAnalysisTemplateOrStr
    source: NotRequired[AnalysisSourceDict]
    source_metadata: NotRequired[AnalysisSourceMetadataDict]
    analysis_parameters: NotRequired[list[AnalysisParameterDict]]
    validations: NotRequired[list[AnalysisTemplateValidationStatusDetailDict]]
    error_message_configuration: NotRequired[ErrorMessageConfigurationDict]
    synthetic_data_parameters: NotRequired[SyntheticDataParametersDict]
