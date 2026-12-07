from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate(SdkBaseModel):
    description: Optional[str] = UNSET
    """A new description for the analysis template."""


class MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict(TypedDict):
    description: NotRequired[str]
