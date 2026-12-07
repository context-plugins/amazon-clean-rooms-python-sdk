from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.column_type import ColumnTypeOrStr


class SyntheticDataColumnProperties(SdkBaseModel):
    column_name: str = Field(alias="columnName")
    """The name of the data column as it appears in the dataset."""

    column_type: ColumnTypeOrStr = Field(alias="columnType")
    """The data type of the column, which determines how the synthetic data generation algorithm processes and
    synthesizes values for this column."""

    is_predictive_value: bool = Field(alias="isPredictiveValue")
    """Indicates if this column contains predictive values that should be treated as target variables in machine
    learning models. This affects how the synthetic data generation preserves statistical relationships."""


class SyntheticDataColumnPropertiesDict(TypedDict):
    column_name: str
    column_type: ColumnTypeOrStr
    is_predictive_value: bool
