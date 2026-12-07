from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_table import IntermediateTable, IntermediateTableDict


class CreateIntermediateTableOutput(SdkBaseModel):
    intermediate_table: IntermediateTable = Field(alias="intermediateTable")


class CreateIntermediateTableOutputDict(TypedDict):
    intermediate_table: IntermediateTableDict
