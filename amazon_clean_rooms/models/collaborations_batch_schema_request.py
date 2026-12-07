from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CollaborationsBatchSchemaRequest(SdkBaseModel):
    names: list[str]
    """The names for the schema objects to retrieve."""


class CollaborationsBatchSchemaRequestDict(TypedDict):
    names: list[str]
