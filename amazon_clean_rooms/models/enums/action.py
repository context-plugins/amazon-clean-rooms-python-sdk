from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action to perform on the change request. Valid values include APPROVE (approve the change), DENY (reject the
    change), CANCEL (cancel the request), and COMMIT (commit after the request is approved). For change requests without
    automatic approval, a member in the collaboration can manually APPROVE or DENY a change request. The collaboration
    owner can manually CANCEL or COMMIT a change request."""

    APPROVE = "APPROVE"
    DENY = "DENY"
    CANCEL = "CANCEL"
    COMMIT = "COMMIT"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
