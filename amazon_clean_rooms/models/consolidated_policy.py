from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consolidated_policy_v1 import ConsolidatedPolicyV1, ConsolidatedPolicyV1Dict


class ConsolidatedPolicy(SdkBaseModel):
    """Exactly one member is set."""

    v1: Optional[ConsolidatedPolicyV1] = UNSET
    """Exactly one member is set."""


class ConsolidatedPolicyDict(TypedDict):
    v1: NotRequired[ConsolidatedPolicyV1Dict]
