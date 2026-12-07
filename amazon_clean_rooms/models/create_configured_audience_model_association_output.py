from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configured_audience_model_association import (
    ConfiguredAudienceModelAssociation,
    ConfiguredAudienceModelAssociationDict,
)


class CreateConfiguredAudienceModelAssociationOutput(SdkBaseModel):
    configured_audience_model_association: ConfiguredAudienceModelAssociation = Field(
        alias="configuredAudienceModelAssociation"
    )


class CreateConfiguredAudienceModelAssociationOutputDict(TypedDict):
    configured_audience_model_association: ConfiguredAudienceModelAssociationDict
