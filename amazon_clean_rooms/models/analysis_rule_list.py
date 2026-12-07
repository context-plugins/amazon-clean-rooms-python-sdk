from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_analyses import AdditionalAnalysesOrStr


class AnalysisRuleList(SdkBaseModel):
    join_columns: list[str] = Field(alias="joinColumns")
    """Columns that can be used to join a configured table with the table of the member who can query and other members'
    configured tables."""

    allowed_join_operators: Optional[list[str]] = Field(default=UNSET, alias="allowedJoinOperators")
    """The logical operators (if any) that are to be used in an INNER JOIN match condition. Default is AND."""

    list_columns: list[str] = Field(alias="listColumns")
    """Columns that can be listed in the output."""

    additional_analyses: Optional[AdditionalAnalysesOrStr] = Field(default=UNSET, alias="additionalAnalyses")
    """An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the
    direct query."""


class AnalysisRuleListDict(TypedDict):
    join_columns: list[str]
    allowed_join_operators: NotRequired[list[str]]
    list_columns: list[str]
    additional_analyses: NotRequired[AdditionalAnalysesOrStr]
