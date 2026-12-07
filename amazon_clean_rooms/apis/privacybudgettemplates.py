from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_privacy_budget_template_error import (
    CreatePrivacyBudgetTemplateErrorBody,
    create_privacy_budget_template_error_mapper,
)
from ..errors.delete_privacy_budget_template_error import (
    DeletePrivacyBudgetTemplateErrorBody,
    delete_privacy_budget_template_error_mapper,
)
from ..errors.get_collaboration_privacy_budget_template_error import (
    GetCollaborationPrivacyBudgetTemplateErrorBody,
    get_collaboration_privacy_budget_template_error_mapper,
)
from ..errors.get_privacy_budget_template_error import (
    GetPrivacyBudgetTemplateErrorBody,
    get_privacy_budget_template_error_mapper,
)
from ..errors.list_collaboration_privacy_budget_templates_error import (
    ListCollaborationPrivacyBudgetTemplatesErrorBody,
    list_collaboration_privacy_budget_templates_error_mapper,
)
from ..errors.list_privacy_budget_templates_error import (
    ListPrivacyBudgetTemplatesErrorBody,
    list_privacy_budget_templates_error_mapper,
)
from ..errors.update_privacy_budget_template_error import (
    UpdatePrivacyBudgetTemplateErrorBody,
    update_privacy_budget_template_error_mapper,
)
from ..models.create_privacy_budget_template_output import CreatePrivacyBudgetTemplateOutput
from ..models.get_collaboration_privacy_budget_template_output import GetCollaborationPrivacyBudgetTemplateOutput
from ..models.get_privacy_budget_template_output import GetPrivacyBudgetTemplateOutput
from ..models.list_collaboration_privacy_budget_templates_output import ListCollaborationPrivacyBudgetTemplatesOutput
from ..models.list_privacy_budget_templates_output import ListPrivacyBudgetTemplatesOutput
from ..models.memberships_privacybudgettemplates_request import (
    MembershipsPrivacybudgettemplatesRequest,
    MembershipsPrivacybudgettemplatesRequestDict,
)
from ..models.memberships_privacybudgettemplates_request_update_privacy_budget_template import (
    MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate,
    MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict,
)
from ..models.update_privacy_budget_template_output import UpdatePrivacyBudgetTemplateOutput
from ..server.server import Server


class Privacybudgettemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PrivacybudgettemplatesWithRawResponse(client, server, auth)

    def create_privacy_budget_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePrivacyBudgetTemplateOutput:
        """Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy
        budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate
        operation.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is created in the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_privacy_budget_template(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a privacy budget template for a specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is deleted from the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    def get_collaboration_privacy_budget_template(
        self,
        collaboration_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCollaborationPrivacyBudgetTemplateOutput:
        """Returns details about a specified privacy budget template.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_template_identifier: A unique identifier for one of your privacy budget templates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration_privacy_budget_template(
                collaboration_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    def get_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPrivacyBudgetTemplateOutput:
        """Returns details for a specified privacy budget template.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    def list_collaboration_privacy_budget_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationPrivacyBudgetTemplatesOutput:
        """Returns an array that summarizes each privacy budget template in a specified collaboration.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_collaboration_privacy_budget_templates(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_privacy_budget_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPrivacyBudgetTemplatesOutput:
        """Returns detailed information about the privacy budget templates in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget templates are retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_privacy_budget_templates(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        body: (
            MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
            | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePrivacyBudgetTemplateOutput:
        """Updates the privacy budget template for the specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is updated in the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template that you want to
                update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PrivacybudgettemplatesWithRawResponse:
        return self._with_raw_response


class AsyncPrivacybudgettemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPrivacybudgettemplatesWithRawResponse(client, server, auth)

    async def create_privacy_budget_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePrivacyBudgetTemplateOutput:
        """Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy
        budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate
        operation.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is created in the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_privacy_budget_template(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a privacy budget template for a specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is deleted from the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    async def get_collaboration_privacy_budget_template(
        self,
        collaboration_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCollaborationPrivacyBudgetTemplateOutput:
        """Returns details about a specified privacy budget template.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_template_identifier: A unique identifier for one of your privacy budget templates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration_privacy_budget_template(
                collaboration_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    async def get_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPrivacyBudgetTemplateOutput:
        """Returns details for a specified privacy budget template.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, request_options=request_options
            ),
        )

    async def list_collaboration_privacy_budget_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationPrivacyBudgetTemplatesOutput:
        """Returns an array that summarizes each privacy budget template in a specified collaboration.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_collaboration_privacy_budget_templates(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_privacy_budget_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPrivacyBudgetTemplatesOutput:
        """Returns detailed information about the privacy budget templates in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget templates are retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_privacy_budget_templates(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        body: (
            MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
            | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePrivacyBudgetTemplateOutput:
        """Updates the privacy budget template for the specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is updated in the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template that you want to
                update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_privacy_budget_template(
                membership_identifier, privacy_budget_template_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPrivacybudgettemplatesWithRawResponse:
        return self._with_raw_response


class PrivacybudgettemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_privacy_budget_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePrivacyBudgetTemplateOutput, CreatePrivacyBudgetTemplateErrorBody]:
        """Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy
        budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate
        operation.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is created in the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePrivacyBudgetTemplateOutput],
            error_mapper=create_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    def delete_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePrivacyBudgetTemplateErrorBody]:
        """Deletes a privacy budget template for a specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is deleted from the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    def get_collaboration_privacy_budget_template(
        self,
        collaboration_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationPrivacyBudgetTemplateOutput, GetCollaborationPrivacyBudgetTemplateErrorBody]:
        """Returns details about a specified privacy budget template.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_template_identifier: A unique identifier for one of your privacy budget templates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationPrivacyBudgetTemplateOutput],
            error_mapper=get_collaboration_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    def get_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPrivacyBudgetTemplateOutput, GetPrivacyBudgetTemplateErrorBody]:
        """Returns details for a specified privacy budget template.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPrivacyBudgetTemplateOutput],
            error_mapper=get_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_privacy_budget_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationPrivacyBudgetTemplatesOutput, ListCollaborationPrivacyBudgetTemplatesErrorBody]:
        """Returns an array that summarizes each privacy budget template in a specified collaboration.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationPrivacyBudgetTemplatesOutput],
            error_mapper=list_collaboration_privacy_budget_templates_error_mapper,
            request_options=request_options,
        )

    def list_privacy_budget_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrivacyBudgetTemplatesOutput, ListPrivacyBudgetTemplatesErrorBody]:
        """Returns detailed information about the privacy budget templates in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget templates are retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPrivacyBudgetTemplatesOutput],
            error_mapper=list_privacy_budget_templates_error_mapper,
            request_options=request_options,
        )

    def update_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        body: (
            MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
            | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePrivacyBudgetTemplateOutput, UpdatePrivacyBudgetTemplateErrorBody]:
        """Updates the privacy budget template for the specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is updated in the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template that you want to
                update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
                    | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePrivacyBudgetTemplateOutput],
            error_mapper=update_privacy_budget_template_error_mapper,
            request_options=request_options,
        )


class AsyncPrivacybudgettemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_privacy_budget_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePrivacyBudgetTemplateOutput, CreatePrivacyBudgetTemplateErrorBody]:
        """Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy
        budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate
        operation.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is created in the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePrivacyBudgetTemplateOutput],
            error_mapper=create_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    async def delete_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePrivacyBudgetTemplateErrorBody]:
        """Deletes a privacy budget template for a specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is deleted from the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration_privacy_budget_template(
        self,
        collaboration_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationPrivacyBudgetTemplateOutput, GetCollaborationPrivacyBudgetTemplateErrorBody]:
        """Returns details about a specified privacy budget template.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_template_identifier: A unique identifier for one of your privacy budget templates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationPrivacyBudgetTemplateOutput],
            error_mapper=get_collaboration_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    async def get_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPrivacyBudgetTemplateOutput, GetPrivacyBudgetTemplateErrorBody]:
        """Returns details for a specified privacy budget template.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPrivacyBudgetTemplateOutput],
            error_mapper=get_privacy_budget_template_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_privacy_budget_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationPrivacyBudgetTemplatesOutput, ListCollaborationPrivacyBudgetTemplatesErrorBody]:
        """Returns an array that summarizes each privacy budget template in a specified collaboration.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationPrivacyBudgetTemplatesOutput],
            error_mapper=list_collaboration_privacy_budget_templates_error_mapper,
            request_options=request_options,
        )

    async def list_privacy_budget_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrivacyBudgetTemplatesOutput, ListPrivacyBudgetTemplatesErrorBody]:
        """Returns detailed information about the privacy budget templates in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget templates are retrieved from the collaboration that this membership belongs to. Accepts a
                membership ID.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgettemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPrivacyBudgetTemplatesOutput],
            error_mapper=list_privacy_budget_templates_error_mapper,
            request_options=request_options,
        )

    async def update_privacy_budget_template(
        self,
        membership_identifier: str,
        privacy_budget_template_identifier: str,
        *,
        body: (
            MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
            | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePrivacyBudgetTemplateOutput, UpdatePrivacyBudgetTemplateErrorBody]:
        """Updates the privacy budget template for the specified collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget template is updated in the collaboration that this membership belongs to. Accepts a membership
                ID.
            privacy_budget_template_identifier: A unique identifier for your privacy budget template that you want to
                update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("privacyBudgetTemplateIdentifier", privacy_budget_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate
                    | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePrivacyBudgetTemplateOutput],
            error_mapper=update_privacy_budget_template_error_mapper,
            request_options=request_options,
        )
