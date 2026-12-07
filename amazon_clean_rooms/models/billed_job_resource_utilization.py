from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BilledJobResourceUtilization(SdkBaseModel):
    units: float
    """The number of Clean Rooms Processing Unit (CRPU) hours that have been billed."""


class BilledJobResourceUtilizationDict(TypedDict):
    units: float
