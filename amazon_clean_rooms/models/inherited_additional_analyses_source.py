from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_variant_hillsy import TypeVariantHillsyOrStr
from .enums.value_inherited_additional_analyses_source import ValueInheritedAdditionalAnalysesSourceOrStr


class InheritedAdditionalAnalysesSource(SdkBaseModel):
    name: str
    """The name of the parent table."""

    id: str
    """The unique identifier of the parent table."""

    type_: TypeVariantHillsyOrStr = Field(alias="type")
    """The type of the parent table."""

    value: ValueInheritedAdditionalAnalysesSourceOrStr
    """The additional analyses setting defined on the parent table."""

    source_account_id: str = Field(alias="sourceAccountId")
    """The Amazon Web Services account ID of the member who owns the parent table."""


class InheritedAdditionalAnalysesSourceDict(TypedDict):
    name: str
    id: str
    type_: TypeVariantHillsyOrStr
    value: ValueInheritedAdditionalAnalysesSourceOrStr
    source_account_id: str
