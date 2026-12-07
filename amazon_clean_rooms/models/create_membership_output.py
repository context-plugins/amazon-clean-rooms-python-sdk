from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .membership import Membership, MembershipDict


class CreateMembershipOutput(SdkBaseModel):
    membership: Membership


class CreateMembershipOutputDict(TypedDict):
    membership: MembershipDict
