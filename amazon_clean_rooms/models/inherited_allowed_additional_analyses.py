from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .inherited_allowed_additional_analyses_source import (
    InheritedAllowedAdditionalAnalysesSource,
    InheritedAllowedAdditionalAnalysesSourceDict,
)


class InheritedAllowedAdditionalAnalyses(SdkBaseModel):
    value: list[str]
    """The effective list of allowed additional analyses inherited from parent tables."""

    sources: list[InheritedAllowedAdditionalAnalysesSource]
    """The list of parent tables that contribute to this inherited constraint."""


class InheritedAllowedAdditionalAnalysesDict(TypedDict):
    value: list[str]
    sources: list[InheritedAllowedAdditionalAnalysesSourceDict]
