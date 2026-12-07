from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .privacy_budget_template import PrivacyBudgetTemplate, PrivacyBudgetTemplateDict


class GetPrivacyBudgetTemplateOutput(SdkBaseModel):
    privacy_budget_template: PrivacyBudgetTemplate = Field(alias="privacyBudgetTemplate")


class GetPrivacyBudgetTemplateOutputDict(TypedDict):
    privacy_budget_template: PrivacyBudgetTemplateDict
