from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Hash(SdkBaseModel):
    sha256: Optional[str] = UNSET
    """The SHA-256 hash value."""


class HashDict(TypedDict):
    sha256: NotRequired[str]
