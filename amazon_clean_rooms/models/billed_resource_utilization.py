from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BilledResourceUtilization(SdkBaseModel):
    units: float
    """The number of Clean Rooms Processing Unit (CRPU) hours that have been billed."""


class BilledResourceUtilizationDict(TypedDict):
    units: float
