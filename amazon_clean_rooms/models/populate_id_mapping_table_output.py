from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PopulateIdMappingTableOutput(SdkBaseModel):
    id_mapping_job_id: str = Field(alias="idMappingJobId")
    """The unique identifier of the mapping job that will populate the ID mapping table."""


class PopulateIdMappingTableOutputDict(TypedDict):
    id_mapping_job_id: str
