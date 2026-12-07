from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_approved_change_type import AutoApprovedChangeTypeOrStr


class CollaborationChangeSpecification(SdkBaseModel):
    auto_approved_change_types: Optional[list[AutoApprovedChangeTypeOrStr]] = Field(
        default=UNSET, alias="autoApprovedChangeTypes"
    )
    """Defines requested updates to properties of the collaboration. Currently, this only supports modifying which
    change types are auto-approved for the collaboration."""


class CollaborationChangeSpecificationDict(TypedDict):
    auto_approved_change_types: NotRequired[list[AutoApprovedChangeTypeOrStr]]
