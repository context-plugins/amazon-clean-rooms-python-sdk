from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollaborationAnalysisTemplateSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the analysis template."""

    create_time: str = Field(alias="createTime")
    """The time that the summary of the analysis template in a collaboration was created."""

    id: str
    """The identifier of the analysis template."""

    name: str
    """The name of the analysis template."""

    update_time: str = Field(alias="updateTime")
    """The time that the summary of the analysis template in the collaboration was last updated."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The unique ARN for the analysis template’s associated collaboration."""

    collaboration_id: str = Field(alias="collaborationId")
    """A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration
    ID."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The identifier used to reference members of the collaboration. Currently only supports Amazon Web Services
    account ID."""

    description: Optional[str] = UNSET
    """The description of the analysis template."""

    is_synthetic_data: Optional[bool] = Field(default=UNSET, alias="isSyntheticData")
    """Indicates if this collaboration analysis template uses synthetic data generation."""


class CollaborationAnalysisTemplateSummaryDict(TypedDict):
    arn: str
    create_time: str
    id: str
    name: str
    update_time: str
    collaboration_arn: str
    collaboration_id: str
    creator_account_id: str
    description: NotRequired[str]
    is_synthetic_data: NotRequired[bool]
