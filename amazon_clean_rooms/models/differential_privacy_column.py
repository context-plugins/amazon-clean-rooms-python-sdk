from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DifferentialPrivacyColumn(SdkBaseModel):
    name: str
    """The name of the column, such as user_id, that contains the unique identifier of your users, whose privacy you
    want to protect. If you want to turn on differential privacy for two or more tables in a collaboration, you must
    configure the same column as the user identifier column in both analysis rules."""


class DifferentialPrivacyColumnDict(TypedDict):
    name: str
