from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: dict[str, str]
    """A map of objects specifying each key name and value."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: dict[str, str]
