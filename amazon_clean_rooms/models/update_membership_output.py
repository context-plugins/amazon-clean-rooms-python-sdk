from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .membership import Membership, MembershipDict


class UpdateMembershipOutput(SdkBaseModel):
    membership: Membership


class UpdateMembershipOutputDict(TypedDict):
    membership: MembershipDict
