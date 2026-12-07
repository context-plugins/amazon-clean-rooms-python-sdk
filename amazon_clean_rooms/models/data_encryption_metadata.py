from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataEncryptionMetadata(SdkBaseModel):
    allow_cleartext: bool = Field(alias="allowCleartext")
    """Indicates whether encrypted tables can contain cleartext data (TRUE) or are to cryptographically process every
    column (FALSE)."""

    allow_duplicates: bool = Field(alias="allowDuplicates")
    """Indicates whether Fingerprint columns can contain duplicate entries (TRUE) or are to contain only non-repeated
    values (FALSE)."""

    allow_joins_on_columns_with_different_names: bool = Field(alias="allowJoinsOnColumnsWithDifferentNames")
    """Indicates whether Fingerprint columns can be joined on any other Fingerprint column with a different name (TRUE)
    or can only be joined on Fingerprint columns of the same name (FALSE)."""

    preserve_nulls: bool = Field(alias="preserveNulls")
    """Indicates whether NULL values are to be copied as NULL to encrypted tables (TRUE) or cryptographically processed
    (FALSE)."""


class DataEncryptionMetadataDict(TypedDict):
    allow_cleartext: bool
    allow_duplicates: bool
    allow_joins_on_columns_with_different_names: bool
    preserve_nulls: bool
