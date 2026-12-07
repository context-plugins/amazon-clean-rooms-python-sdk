from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .differential_privacy_column import DifferentialPrivacyColumn, DifferentialPrivacyColumnDict


class DifferentialPrivacyConfiguration(SdkBaseModel):
    columns: list[DifferentialPrivacyColumn]
    """The name of the column (such as user_id) that contains the unique identifier of your users whose privacy you want
    to protect. If you want to turn on diﬀerential privacy for two or more tables in a collaboration, you must conﬁgure
    the same column as the user identiﬁer column in both analysis rules."""


class DifferentialPrivacyConfigurationDict(TypedDict):
    columns: list[DifferentialPrivacyColumnDict]
