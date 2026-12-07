from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schema import Schema, SchemaDict


class GetSchemaOutput(SdkBaseModel):
    schema_value: Schema = Field(alias="schema")


class GetSchemaOutputDict(TypedDict):
    schema_value: SchemaDict
