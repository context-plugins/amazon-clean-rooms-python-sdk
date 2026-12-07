from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .collaboration_privacy_budget_template import (
    CollaborationPrivacyBudgetTemplate,
    CollaborationPrivacyBudgetTemplateDict,
)


class GetCollaborationPrivacyBudgetTemplateOutput(SdkBaseModel):
    collaboration_privacy_budget_template: CollaborationPrivacyBudgetTemplate = Field(
        alias="collaborationPrivacyBudgetTemplate"
    )


class GetCollaborationPrivacyBudgetTemplateOutputDict(TypedDict):
    collaboration_privacy_budget_template: CollaborationPrivacyBudgetTemplateDict
