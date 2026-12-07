from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table import ConfiguredTable, ConfiguredTableDict


class UpdateConfiguredTableOutput(SdkBaseModel):
    configured_table: ConfiguredTable = Field(alias="configuredTable")


class UpdateConfiguredTableOutputDict(TypedDict):
    configured_table: ConfiguredTableDict
