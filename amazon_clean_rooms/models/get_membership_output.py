from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .membership import Membership, MembershipDict


class GetMembershipOutput(SdkBaseModel):
    membership: Membership


class GetMembershipOutputDict(TypedDict):
    membership: MembershipDict
