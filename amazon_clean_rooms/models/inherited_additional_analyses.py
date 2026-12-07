from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value import ValueOrStr
from .inherited_additional_analyses_source import (
    InheritedAdditionalAnalysesSource,
    InheritedAdditionalAnalysesSourceDict,
)


class InheritedAdditionalAnalyses(SdkBaseModel):
    value: ValueOrStr
    """The effective additional analyses setting inherited from parent tables."""

    sources: list[InheritedAdditionalAnalysesSource]
    """The list of parent tables that contribute to this inherited constraint."""


class InheritedAdditionalAnalysesDict(TypedDict):
    value: ValueOrStr
    sources: list[InheritedAdditionalAnalysesSourceDict]
