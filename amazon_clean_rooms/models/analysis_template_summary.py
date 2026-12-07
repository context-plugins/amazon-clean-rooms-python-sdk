from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisTemplateSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the analysis template."""

    create_time: str = Field(alias="createTime")
    """The time that the analysis template summary was created."""

    id: str
    """The identifier of the analysis template."""

    name: str
    """The name of the analysis template."""

    update_time: str = Field(alias="updateTime")
    """The time that the analysis template summary was last updated."""

    membership_arn: str = Field(alias="membershipArn")
    """The Amazon Resource Name (ARN) of the member who created the analysis template."""

    membership_id: str = Field(alias="membershipId")
    """The identifier for a membership resource."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the analysis template summary’s associated collaboration."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier for the collaboration that the analysis template summary belongs to. Currently accepts
    collaboration ID."""

    description: Optional[str] = UNSET
    """The description of the analysis template."""

    is_synthetic_data: Optional[bool] = Field(default=UNSET, alias="isSyntheticData")
    """Indicates if this analysis template summary generated synthetic data."""


class AnalysisTemplateSummaryDict(TypedDict):
    arn: str
    create_time: str
    id: str
    name: str
    update_time: str
    membership_arn: str
    membership_id: str
    collaboration_arn: str
    collaboration_id: str
    description: NotRequired[str]
    is_synthetic_data: NotRequired[bool]
