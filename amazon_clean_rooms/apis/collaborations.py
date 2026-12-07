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
from ..errors.create_collaboration_error import CreateCollaborationErrorBody, create_collaboration_error_mapper
from ..errors.delete_collaboration_error import DeleteCollaborationErrorBody, delete_collaboration_error_mapper
from ..errors.get_collaboration_error import GetCollaborationErrorBody, get_collaboration_error_mapper
from ..errors.list_collaborations_error import ListCollaborationsErrorBody, list_collaborations_error_mapper
from ..errors.update_collaboration_error import UpdateCollaborationErrorBody, update_collaboration_error_mapper
from ..models.collaborations_request import CollaborationsRequest, CollaborationsRequestDict
from ..models.collaborations_request_update_collaboration import (
    CollaborationsRequestUpdateCollaboration,
    CollaborationsRequestUpdateCollaborationDict,
)
from ..models.create_collaboration_output import CreateCollaborationOutput
from ..models.get_collaboration_output import GetCollaborationOutput
from ..models.list_collaborations_output import ListCollaborationsOutput
from ..models.update_collaboration_output import UpdateCollaborationOutput
from ..server.server import Server


class Collaborations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CollaborationsWithRawResponse(client, server, auth)

    def create_collaboration(
        self,
        *,
        body: CollaborationsRequest | CollaborationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCollaborationOutput:
        """Creates a new collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_collaboration(body=body, request_options=request_options))

    def delete_collaboration(
        self, collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a collaboration. It can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_collaboration(collaboration_identifier, request_options=request_options)
        )

    def get_collaboration(
        self, collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCollaborationOutput:
        """Returns metadata about a collaboration.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration(collaboration_identifier, request_options=request_options)
        )

    def list_collaborations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        member_status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationsOutput:
        """Lists collaborations the caller owns, is active in, or has been invited to.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            member_status: The caller's status in a collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_collaborations(
                next_token=next_token,
                max_results=max_results,
                member_status=member_status,
                request_options=request_options,
            ),
        )

    def update_collaboration(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCollaborationOutput:
        """Updates collaboration metadata and can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_collaboration(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CollaborationsWithRawResponse:
        return self._with_raw_response


class AsyncCollaborations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCollaborationsWithRawResponse(client, server, auth)

    async def create_collaboration(
        self,
        *,
        body: CollaborationsRequest | CollaborationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCollaborationOutput:
        """Creates a new collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_collaboration(body=body, request_options=request_options))

    async def delete_collaboration(
        self, collaboration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a collaboration. It can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_collaboration(
                collaboration_identifier, request_options=request_options
            ),
        )

    async def get_collaboration(
        self, collaboration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCollaborationOutput:
        """Returns metadata about a collaboration.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration(collaboration_identifier, request_options=request_options)
        )

    async def list_collaborations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        member_status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationsOutput:
        """Lists collaborations the caller owns, is active in, or has been invited to.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            member_status: The caller's status in a collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_collaborations(
                next_token=next_token,
                max_results=max_results,
                member_status=member_status,
                request_options=request_options,
            ),
        )

    async def update_collaboration(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCollaborationOutput:
        """Updates collaboration metadata and can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_collaboration(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCollaborationsWithRawResponse:
        return self._with_raw_response


class CollaborationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_collaboration(
        self,
        *,
        body: CollaborationsRequest | CollaborationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCollaborationOutput, CreateCollaborationErrorBody]:
        """Creates a new collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsRequest | CollaborationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCollaborationOutput],
            error_mapper=create_collaboration_error_mapper,
            request_options=request_options,
        )

    def delete_collaboration(
        self, collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCollaborationErrorBody]:
        """Deletes a collaboration. It can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_collaboration_error_mapper,
            request_options=request_options,
        )

    def get_collaboration(
        self, collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCollaborationOutput, GetCollaborationErrorBody]:
        """Returns metadata about a collaboration.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationOutput],
            error_mapper=get_collaboration_error_mapper,
            request_options=request_options,
        )

    def list_collaborations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        member_status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationsOutput, ListCollaborationsErrorBody]:
        """Lists collaborations the caller owns, is active in, or has been invited to.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            member_status: The caller's status in a collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("memberStatus", member_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationsOutput],
            error_mapper=list_collaborations_error_mapper,
            request_options=request_options,
        )

    def update_collaboration(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCollaborationOutput, UpdateCollaborationErrorBody]:
        """Updates collaboration metadata and can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCollaborationOutput],
            error_mapper=update_collaboration_error_mapper,
            request_options=request_options,
        )


class AsyncCollaborationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_collaboration(
        self,
        *,
        body: CollaborationsRequest | CollaborationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCollaborationOutput, CreateCollaborationErrorBody]:
        """Creates a new collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsRequest | CollaborationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCollaborationOutput],
            error_mapper=create_collaboration_error_mapper,
            request_options=request_options,
        )

    async def delete_collaboration(
        self, collaboration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCollaborationErrorBody]:
        """Deletes a collaboration. It can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_collaboration_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration(
        self, collaboration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCollaborationOutput, GetCollaborationErrorBody]:
        """Returns metadata about a collaboration.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationOutput],
            error_mapper=get_collaboration_error_mapper,
            request_options=request_options,
        )

    async def list_collaborations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        member_status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationsOutput, ListCollaborationsErrorBody]:
        """Lists collaborations the caller owns, is active in, or has been invited to.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            member_status: The caller's status in a collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("memberStatus", member_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationsOutput],
            error_mapper=list_collaborations_error_mapper,
            request_options=request_options,
        )

    async def update_collaboration(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCollaborationOutput, UpdateCollaborationErrorBody]:
        """Updates collaboration metadata and can only be called by the collaboration owner.

        Args:
            collaboration_identifier: The identifier for the collaboration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCollaborationOutput],
            error_mapper=update_collaboration_error_mapper,
            request_options=request_options,
        )
