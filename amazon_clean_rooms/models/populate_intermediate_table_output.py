from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PopulateIntermediateTableOutput(SdkBaseModel):
    analysis_id: str = Field(alias="analysisId")
    """The identifier for the protected query execution that populated the intermediate table."""

    analysis_type: Literal["QUERY"] = Field(default="QUERY", alias="analysisType")
    """The type of analysis performed to populate the intermediate table."""

    version_id: str = Field(alias="versionId")
    """The unique identifier of the version created by this population operation."""


class PopulateIntermediateTableOutputDict(TypedDict):
    analysis_id: str
    analysis_type: Literal["QUERY"]
    version_id: str
