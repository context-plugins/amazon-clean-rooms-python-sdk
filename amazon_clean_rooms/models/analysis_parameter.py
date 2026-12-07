from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_clean_rooms_service_analysistemplates_api import TypeAwsCleanRoomsServiceAnalysistemplatesApiOrStr


class AnalysisParameter(SdkBaseModel):
    name: str
    """The name of the parameter. The name must use only alphanumeric or underscore (_) characters."""

    type_: TypeAwsCleanRoomsServiceAnalysistemplatesApiOrStr = Field(alias="type")
    """The type of parameter."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """Optional. The default value that is applied in the analysis template. The member who can query can override this
    value in the query editor."""


class AnalysisParameterDict(TypedDict):
    name: str
    type_: TypeAwsCleanRoomsServiceAnalysistemplatesApiOrStr
    default_value: NotRequired[str]
