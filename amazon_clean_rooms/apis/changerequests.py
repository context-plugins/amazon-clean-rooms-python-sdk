from __future__ import annotations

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
from ..errors.create_collaboration_change_request_error import (
    CreateCollaborationChangeRequestErrorBody,
    create_collaboration_change_request_error_mapper,
)
from ..errors.get_collaboration_change_request_error import (
    GetCollaborationChangeRequestErrorBody,
    get_collaboration_change_request_error_mapper,
)
from ..errors.list_collaboration_change_requests_error import (
    ListCollaborationChangeRequestsErrorBody,
    list_collaboration_change_requests_error_mapper,
)
from ..errors.update_collaboration_change_request_error import (
    UpdateCollaborationChangeRequestErrorBody,
    update_collaboration_change_request_error_mapper,
)
from ..models.collaborations_change_requests_request import (
    CollaborationsChangeRequestsRequest,
    CollaborationsChangeRequestsRequestDict,
)
from ..models.collaborations_change_requests_request_update_collaboration_change_request import (
    CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest,
    CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict,
)
from ..models.create_collaboration_change_request_output import CreateCollaborationChangeRequestOutput
from ..models.enums.status_list_collaboration_change_requests import StatusListCollaborationChangeRequestsOrStr
from ..models.get_collaboration_change_request_output import GetCollaborationChangeRequestOutput
from ..models.list_collaboration_change_requests_output import ListCollaborationChangeRequestsOutput
from ..models.update_collaboration_change_request_output import UpdateCollaborationChangeRequestOutput
from ..server.server import Server


class Changerequests:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ChangerequestsWithRawResponse(client, server, auth)

    def create_collaboration_change_request(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCollaborationChangeRequestOutput:
        """Creates a new change request to modify an existing collaboration. This enables post-creation modifications to
        collaborations through a structured API-driven approach.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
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
            self._with_raw_response.create_collaboration_change_request(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    def get_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCollaborationChangeRequestOutput:
        """Retrieves detailed information about a specific collaboration change request.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            change_request_identifier: A unique identifier for the change request to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration_change_request(
                collaboration_identifier, change_request_identifier, request_options=request_options
            ),
        )

    def list_collaboration_change_requests(
        self,
        collaboration_identifier: str,
        *,
        status: StatusListCollaborationChangeRequestsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationChangeRequestsOutput:
        """Lists all change requests for a collaboration with pagination support. Returns change requests sorted by
        creation time.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            status: A filter to only return change requests with the specified status.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_collaboration_change_requests(
                collaboration_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        body: (
            CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
            | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCollaborationChangeRequestOutput:
        """Updates an existing collaboration change request. This operation allows approval actions for pending change
        requests in collaborations (APPROVE, DENY, CANCEL, COMMIT). For change requests without automatic approval, a
        member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually
        CANCEL or COMMIT a change request.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the change request to be
                updated.
            change_request_identifier: The unique identifier of the specific change request to be updated within the
                collaboration.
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
            self._with_raw_response.update_collaboration_change_request(
                collaboration_identifier, change_request_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ChangerequestsWithRawResponse:
        return self._with_raw_response


class AsyncChangerequests:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncChangerequestsWithRawResponse(client, server, auth)

    async def create_collaboration_change_request(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCollaborationChangeRequestOutput:
        """Creates a new change request to modify an existing collaboration. This enables post-creation modifications to
        collaborations through a structured API-driven approach.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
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
            await self._with_raw_response.create_collaboration_change_request(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    async def get_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCollaborationChangeRequestOutput:
        """Retrieves detailed information about a specific collaboration change request.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            change_request_identifier: A unique identifier for the change request to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration_change_request(
                collaboration_identifier, change_request_identifier, request_options=request_options
            ),
        )

    async def list_collaboration_change_requests(
        self,
        collaboration_identifier: str,
        *,
        status: StatusListCollaborationChangeRequestsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationChangeRequestsOutput:
        """Lists all change requests for a collaboration with pagination support. Returns change requests sorted by
        creation time.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            status: A filter to only return change requests with the specified status.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_collaboration_change_requests(
                collaboration_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        body: (
            CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
            | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCollaborationChangeRequestOutput:
        """Updates an existing collaboration change request. This operation allows approval actions for pending change
        requests in collaborations (APPROVE, DENY, CANCEL, COMMIT). For change requests without automatic approval, a
        member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually
        CANCEL or COMMIT a change request.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the change request to be
                updated.
            change_request_identifier: The unique identifier of the specific change request to be updated within the
                collaboration.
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
            await self._with_raw_response.update_collaboration_change_request(
                collaboration_identifier, change_request_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncChangerequestsWithRawResponse:
        return self._with_raw_response


class ChangerequestsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_collaboration_change_request(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCollaborationChangeRequestOutput, CreateCollaborationChangeRequestErrorBody]:
        """Creates a new change request to modify an existing collaboration. This enables post-creation modifications to
        collaborations through a structured API-driven approach.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/changeRequests"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCollaborationChangeRequestOutput],
            error_mapper=create_collaboration_change_request_error_mapper,
            request_options=request_options,
        )

    def get_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationChangeRequestOutput, GetCollaborationChangeRequestErrorBody]:
        """Retrieves detailed information about a specific collaboration change request.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            change_request_identifier: A unique identifier for the change request to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("changeRequestIdentifier", change_request_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationChangeRequestOutput],
            error_mapper=get_collaboration_change_request_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_change_requests(
        self,
        collaboration_identifier: str,
        *,
        status: StatusListCollaborationChangeRequestsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationChangeRequestsOutput, ListCollaborationChangeRequestsErrorBody]:
        """Lists all change requests for a collaboration with pagination support. Returns change requests sorted by
        creation time.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            status: A filter to only return change requests with the specified status.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/changeRequests"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[StatusListCollaborationChangeRequestsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationChangeRequestsOutput],
            error_mapper=list_collaboration_change_requests_error_mapper,
            request_options=request_options,
        )

    def update_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        body: (
            CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
            | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCollaborationChangeRequestOutput, UpdateCollaborationChangeRequestErrorBody]:
        """Updates an existing collaboration change request. This operation allows approval actions for pending change
        requests in collaborations (APPROVE, DENY, CANCEL, COMMIT). For change requests without automatic approval, a
        member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually
        CANCEL or COMMIT a change request.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the change request to be
                updated.
            change_request_identifier: The unique identifier of the specific change request to be updated within the
                collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("changeRequestIdentifier", change_request_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
                    | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCollaborationChangeRequestOutput],
            error_mapper=update_collaboration_change_request_error_mapper,
            request_options=request_options,
        )


class AsyncChangerequestsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_collaboration_change_request(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCollaborationChangeRequestOutput, CreateCollaborationChangeRequestErrorBody]:
        """Creates a new change request to modify an existing collaboration. This enables post-creation modifications to
        collaborations through a structured API-driven approach.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/changeRequests"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCollaborationChangeRequestOutput],
            error_mapper=create_collaboration_change_request_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationChangeRequestOutput, GetCollaborationChangeRequestErrorBody]:
        """Retrieves detailed information about a specific collaboration change request.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            change_request_identifier: A unique identifier for the change request to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("changeRequestIdentifier", change_request_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationChangeRequestOutput],
            error_mapper=get_collaboration_change_request_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_change_requests(
        self,
        collaboration_identifier: str,
        *,
        status: StatusListCollaborationChangeRequestsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationChangeRequestsOutput, ListCollaborationChangeRequestsErrorBody]:
        """Lists all change requests for a collaboration with pagination support. Returns change requests sorted by
        creation time.

        Args:
            collaboration_identifier: The identifier of the collaboration that the change request is made against.
            status: A filter to only return change requests with the specified status.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/changeRequests"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[StatusListCollaborationChangeRequestsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationChangeRequestsOutput],
            error_mapper=list_collaboration_change_requests_error_mapper,
            request_options=request_options,
        )

    async def update_collaboration_change_request(
        self,
        collaboration_identifier: str,
        change_request_identifier: str,
        *,
        body: (
            CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
            | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCollaborationChangeRequestOutput, UpdateCollaborationChangeRequestErrorBody]:
        """Updates an existing collaboration change request. This operation allows approval actions for pending change
        requests in collaborations (APPROVE, DENY, CANCEL, COMMIT). For change requests without automatic approval, a
        member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually
        CANCEL or COMMIT a change request.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the change request to be
                updated.
            change_request_identifier: The unique identifier of the specific change request to be updated within the
                collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("changeRequestIdentifier", change_request_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest
                    | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCollaborationChangeRequestOutput],
            error_mapper=update_collaboration_change_request_error_mapper,
            request_options=request_options,
        )
