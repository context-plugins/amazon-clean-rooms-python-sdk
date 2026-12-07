from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inherited_additional_analyses import InheritedAdditionalAnalyses, InheritedAdditionalAnalysesDict
from .inherited_allowed_additional_analyses import (
    InheritedAllowedAdditionalAnalyses,
    InheritedAllowedAdditionalAnalysesDict,
)
from .inherited_allowed_result_receivers import InheritedAllowedResultReceivers, InheritedAllowedResultReceiversDict
from .inherited_disallowed_output_columns import InheritedDisallowedOutputColumns, InheritedDisallowedOutputColumnsDict


class IntermediateTableInheritedConstraints(SdkBaseModel):
    additional_analyses: Optional[InheritedAdditionalAnalyses] = Field(default=UNSET, alias="additionalAnalyses")
    allowed_additional_analyses: Optional[InheritedAllowedAdditionalAnalyses] = Field(
        default=UNSET, alias="allowedAdditionalAnalyses"
    )
    allowed_result_receivers: Optional[InheritedAllowedResultReceivers] = Field(
        default=UNSET, alias="allowedResultReceivers"
    )
    disallowed_output_columns: Optional[InheritedDisallowedOutputColumns] = Field(
        default=UNSET, alias="disallowedOutputColumns"
    )


class IntermediateTableInheritedConstraintsDict(TypedDict):
    additional_analyses: NotRequired[InheritedAdditionalAnalysesDict]
    allowed_additional_analyses: NotRequired[InheritedAllowedAdditionalAnalysesDict]
    allowed_result_receivers: NotRequired[InheritedAllowedResultReceiversDict]
    disallowed_output_columns: NotRequired[InheritedDisallowedOutputColumnsDict]
