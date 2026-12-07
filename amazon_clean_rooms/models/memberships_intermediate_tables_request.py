from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .population_analysis_configuration import PopulationAnalysisConfiguration, PopulationAnalysisConfigurationDict


class MembershipsIntermediateTablesRequest(SdkBaseModel):
    name: str
    """The display name for the intermediate table."""

    description: Optional[str] = UNSET
    """A description of the intermediate table."""

    population_analysis_configuration: PopulationAnalysisConfiguration = Field(alias="populationAnalysisConfiguration")
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer-managed KMS key used to encrypt the intermediate table data."""

    retention_in_days: Optional[int] = Field(default=UNSET, alias="retentionInDays")
    """The number of days to retain populated data versions."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""


class MembershipsIntermediateTablesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    population_analysis_configuration: PopulationAnalysisConfigurationDict
    kms_key_arn: NotRequired[str]
    retention_in_days: NotRequired[int]
    tags: NotRequired[dict[str, str]]
