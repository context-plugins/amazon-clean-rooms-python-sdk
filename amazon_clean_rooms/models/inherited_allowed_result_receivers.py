from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .inherited_allowed_result_receivers_source import (
    InheritedAllowedResultReceiversSource,
    InheritedAllowedResultReceiversSourceDict,
)


class InheritedAllowedResultReceivers(SdkBaseModel):
    value: list[str]
    """The effective list of Amazon Web Services account IDs allowed to receive results, inherited from parent
    tables."""

    sources: list[InheritedAllowedResultReceiversSource]
    """The list of parent tables that contribute to this inherited constraint."""


class InheritedAllowedResultReceiversDict(TypedDict):
    value: list[str]
    sources: list[InheritedAllowedResultReceiversSourceDict]
