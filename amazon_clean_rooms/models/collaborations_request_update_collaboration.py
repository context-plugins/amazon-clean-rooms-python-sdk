from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analytics_engine_variant_uiwegg import AnalyticsEngineVariantUiweggOrStr


class CollaborationsRequestUpdateCollaboration(SdkBaseModel):
    name: Optional[str] = UNSET
    """A human-readable identifier provided by the collaboration owner. Display names are not unique."""

    description: Optional[str] = UNSET
    """A description of the collaboration."""

    analytics_engine: Optional[AnalyticsEngineVariantUiweggOrStr] = Field(default=UNSET, alias="analyticsEngine")
    """The analytics engine. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be available."""


class CollaborationsRequestUpdateCollaborationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    analytics_engine: NotRequired[AnalyticsEngineVariantUiweggOrStr]
