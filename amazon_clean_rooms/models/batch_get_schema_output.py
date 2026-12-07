from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_schema_error import BatchGetSchemaError, BatchGetSchemaErrorDict
from .schema import Schema, SchemaDict


class BatchGetSchemaOutput(SdkBaseModel):
    schemas: list[Schema]
    """The retrieved list of schemas."""

    errors: list[BatchGetSchemaError]
    """Error reasons for schemas that could not be retrieved. One error is returned for every schema that could not be
    retrieved."""


class BatchGetSchemaOutputDict(TypedDict):
    schemas: list[SchemaDict]
    errors: list[BatchGetSchemaErrorDict]
