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
from ..errors.create_membership_error import CreateMembershipErrorBody, create_membership_error_mapper
from ..errors.delete_membership_error import DeleteMembershipErrorBody, delete_membership_error_mapper
from ..errors.get_membership_error import GetMembershipErrorBody, get_membership_error_mapper
from ..errors.list_memberships_error import ListMembershipsErrorBody, list_memberships_error_mapper
from ..errors.update_membership_error import UpdateMembershipErrorBody, update_membership_error_mapper
from ..models.create_membership_output import CreateMembershipOutput
from ..models.get_membership_output import GetMembershipOutput
from ..models.list_memberships_output import ListMembershipsOutput
from ..models.memberships_request import MembershipsRequest, MembershipsRequestDict
from ..models.memberships_request_update_membership import (
    MembershipsRequestUpdateMembership,
    MembershipsRequestUpdateMembershipDict,
)
from ..models.update_membership_output import UpdateMembershipOutput
from ..server.server import Server


class Memberships:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MembershipsWithRawResponse(client, server, auth)

    def create_membership(
        self,
        *,
        body: MembershipsRequest | MembershipsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMembershipOutput:
        """Creates a membership for a specific collaboration identifier and joins the collaboration.

        Args:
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
        return unwrap(self._with_raw_response.create_membership(body=body, request_options=request_options))

    def delete_membership(
        self, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified membership. All resources under a membership must be deleted.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_membership(membership_identifier, request_options=request_options))

    def get_membership(
        self, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMembershipOutput:
        """Retrieves a specified membership for an identifier.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_membership(membership_identifier, request_options=request_options))

    def list_memberships(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembershipsOutput:
        """Lists all memberships resources within the caller's account.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            status: A filter which will return only memberships in the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_memberships(
                next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    def update_membership(
        self,
        membership_identifier: str,
        *,
        body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMembershipOutput:
        """Updates a membership.

        Args:
            membership_identifier: The unique identifier of the membership.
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
            self._with_raw_response.update_membership(membership_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MembershipsWithRawResponse:
        return self._with_raw_response


class AsyncMemberships:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMembershipsWithRawResponse(client, server, auth)

    async def create_membership(
        self,
        *,
        body: MembershipsRequest | MembershipsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMembershipOutput:
        """Creates a membership for a specific collaboration identifier and joins the collaboration.

        Args:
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
        return unwrap(await self._with_raw_response.create_membership(body=body, request_options=request_options))

    async def delete_membership(
        self, membership_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified membership. All resources under a membership must be deleted.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            await self._with_raw_response.delete_membership(membership_identifier, request_options=request_options)
        )

    async def get_membership(
        self, membership_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMembershipOutput:
        """Retrieves a specified membership for an identifier.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_membership(membership_identifier, request_options=request_options)
        )

    async def list_memberships(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembershipsOutput:
        """Lists all memberships resources within the caller's account.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            status: A filter which will return only memberships in the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_memberships(
                next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    async def update_membership(
        self,
        membership_identifier: str,
        *,
        body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMembershipOutput:
        """Updates a membership.

        Args:
            membership_identifier: The unique identifier of the membership.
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
            await self._with_raw_response.update_membership(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMembershipsWithRawResponse:
        return self._with_raw_response


class MembershipsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_membership(
        self,
        *,
        body: MembershipsRequest | MembershipsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembershipOutput, CreateMembershipErrorBody]:
        """Creates a membership for a specific collaboration identifier and joins the collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsRequest | MembershipsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMembershipOutput],
            error_mapper=create_membership_error_mapper,
            request_options=request_options,
        )

    def delete_membership(
        self, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMembershipErrorBody]:
        """Deletes a specified membership. All resources under a membership must be deleted.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_membership_error_mapper,
            request_options=request_options,
        )

    def get_membership(
        self, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMembershipOutput, GetMembershipErrorBody]:
        """Retrieves a specified membership for an identifier.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMembershipOutput],
            error_mapper=get_membership_error_mapper,
            request_options=request_options,
        )

    def list_memberships(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembershipsOutput, ListMembershipsErrorBody]:
        """Lists all memberships resources within the caller's account.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            status: A filter which will return only memberships in the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembershipsOutput],
            error_mapper=list_memberships_error_mapper,
            request_options=request_options,
        )

    def update_membership(
        self,
        membership_identifier: str,
        *,
        body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMembershipOutput, UpdateMembershipErrorBody]:
        """Updates a membership.

        Args:
            membership_identifier: The unique identifier of the membership.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMembershipOutput],
            error_mapper=update_membership_error_mapper,
            request_options=request_options,
        )


class AsyncMembershipsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_membership(
        self,
        *,
        body: MembershipsRequest | MembershipsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembershipOutput, CreateMembershipErrorBody]:
        """Creates a membership for a specific collaboration identifier and joins the collaboration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsRequest | MembershipsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMembershipOutput],
            error_mapper=create_membership_error_mapper,
            request_options=request_options,
        )

    async def delete_membership(
        self, membership_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMembershipErrorBody]:
        """Deletes a specified membership. All resources under a membership must be deleted.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_membership_error_mapper,
            request_options=request_options,
        )

    async def get_membership(
        self, membership_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMembershipOutput, GetMembershipErrorBody]:
        """Retrieves a specified membership for an identifier.

        Args:
            membership_identifier: The identifier for a membership resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMembershipOutput],
            error_mapper=get_membership_error_mapper,
            request_options=request_options,
        )

    async def list_memberships(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembershipsOutput, ListMembershipsErrorBody]:
        """Lists all memberships resources within the caller's account.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            status: A filter which will return only memberships in the specified status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembershipsOutput],
            error_mapper=list_memberships_error_mapper,
            request_options=request_options,
        )

    async def update_membership(
        self,
        membership_identifier: str,
        *,
        body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMembershipOutput, UpdateMembershipErrorBody]:
        """Updates a membership.

        Args:
            membership_identifier: The unique identifier of the membership.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/memberships/{membershipIdentifier}"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMembershipOutput],
            error_mapper=update_membership_error_mapper,
            request_options=request_options,
        )
