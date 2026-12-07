from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_table_association import ConfiguredTableAssociation, ConfiguredTableAssociationDict


class GetConfiguredTableAssociationOutput(SdkBaseModel):
    configured_table_association: ConfiguredTableAssociation = Field(alias="configuredTableAssociation")


class GetConfiguredTableAssociationOutputDict(TypedDict):
    configured_table_association: ConfiguredTableAssociationDict
