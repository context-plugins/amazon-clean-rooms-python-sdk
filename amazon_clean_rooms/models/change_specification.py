from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collaboration_change_specification import CollaborationChangeSpecification, CollaborationChangeSpecificationDict
from .member_change_specification import MemberChangeSpecification, MemberChangeSpecificationDict


class ChangeSpecification(SdkBaseModel):
    """Exactly one member is set."""

    member: Optional[MemberChangeSpecification] = UNSET
    collaboration: Optional[CollaborationChangeSpecification] = UNSET


class ChangeSpecificationDict(TypedDict):
    member: NotRequired[MemberChangeSpecificationDict]
    collaboration: NotRequired[CollaborationChangeSpecificationDict]
