from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation(SdkBaseModel):
    description: Optional[str] = UNSET
    """A new description for the configured audience model association."""

    name: Optional[str] = UNSET
    """A new name for the configured audience model association."""


class MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
