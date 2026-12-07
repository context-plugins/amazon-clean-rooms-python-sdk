from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .synthetic_data_column_properties import SyntheticDataColumnProperties, SyntheticDataColumnPropertiesDict


class ColumnClassificationDetails(SdkBaseModel):
    column_mapping: list[SyntheticDataColumnProperties] = Field(alias="columnMapping")
    """A mapping that defines the classification of data columns for synthetic data generation and specifies how each
    column should be handled during the privacy-preserving data synthesis process."""


class ColumnClassificationDetailsDict(TypedDict):
    column_mapping: list[SyntheticDataColumnPropertiesDict]
