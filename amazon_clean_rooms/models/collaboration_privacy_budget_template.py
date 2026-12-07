from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.auto_refresh_calendarmonth import AutoRefreshCalendarmonthOrStr
from .enums.privacy_budget_type_aws_clean_rooms_service_privacybudgettemplates_api import (
    PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr,
)
from .privacy_budget_template_parameters_output import (
    PrivacyBudgetTemplateParametersOutput,
    PrivacyBudgetTemplateParametersOutputDict,
)


class CollaborationPrivacyBudgetTemplate(SdkBaseModel):
    id: str
    """The unique identifier of the collaboration privacy budget template."""

    arn: str
    """The ARN of the collaboration privacy budget template."""

    collaboration_id: str = Field(alias="collaborationId")
    """The unique identifier of the collaboration that includes this collaboration privacy budget template."""

    collaboration_arn: str = Field(alias="collaborationArn")
    """The ARN of the collaboration that includes this collaboration privacy budget template."""

    creator_account_id: str = Field(alias="creatorAccountId")
    """The unique identifier of the account that created this collaboration privacy budget template."""

    create_time: str = Field(alias="createTime")
    """The time at which the collaboration privacy budget template was created."""

    update_time: str = Field(alias="updateTime")
    """The most recent time at which the collaboration privacy budget template was updated."""

    privacy_budget_type: PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr = Field(
        alias="privacyBudgetType"
    )
    """The type of privacy budget template."""

    auto_refresh: AutoRefreshCalendarmonthOrStr = Field(alias="autoRefresh")
    """How often the privacy budget refreshes. If you plan to regularly bring new data into the collaboration, use
    CALENDAR_MONTH to automatically get a new privacy budget for the collaboration every calendar month. Choosing this
    option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queried across
    refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget refreshes."""

    parameters: PrivacyBudgetTemplateParametersOutput
    """Exactly one member is set."""


class CollaborationPrivacyBudgetTemplateDict(TypedDict):
    id: str
    arn: str
    collaboration_id: str
    collaboration_arn: str
    creator_account_id: str
    create_time: str
    update_time: str
    privacy_budget_type: PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr
    auto_refresh: AutoRefreshCalendarmonthOrStr
    parameters: PrivacyBudgetTemplateParametersOutputDict
