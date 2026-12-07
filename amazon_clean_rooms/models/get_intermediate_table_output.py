from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table import IntermediateTable, IntermediateTableDict


class GetIntermediateTableOutput(SdkBaseModel):
    intermediate_table: IntermediateTable = Field(alias="intermediateTable")


class GetIntermediateTableOutputDict(TypedDict):
    intermediate_table: IntermediateTableDict
