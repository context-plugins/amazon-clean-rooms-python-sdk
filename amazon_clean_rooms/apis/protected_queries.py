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
from ..errors.get_protected_query_error import GetProtectedQueryErrorBody, get_protected_query_error_mapper
from ..errors.list_protected_queries_error import ListProtectedQueriesErrorBody, list_protected_queries_error_mapper
from ..errors.start_protected_query_error import StartProtectedQueryErrorBody, start_protected_query_error_mapper
from ..errors.update_protected_query_error import UpdateProtectedQueryErrorBody, update_protected_query_error_mapper
from ..models.get_protected_query_output import GetProtectedQueryOutput
from ..models.list_protected_queries_output import ListProtectedQueriesOutput
from ..models.memberships_protected_queries_request import (
    MembershipsProtectedQueriesRequest,
    MembershipsProtectedQueriesRequestDict,
)
from ..models.memberships_protected_queries_request_start_protected_query import (
    MembershipsProtectedQueriesRequestStartProtectedQuery,
    MembershipsProtectedQueriesRequestStartProtectedQueryDict,
)
from ..models.start_protected_query_output import StartProtectedQueryOutput
from ..models.update_protected_query_output import UpdateProtectedQueryOutput
from ..server.server import Server


class ProtectedQueries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProtectedQueriesWithRawResponse(client, server, auth)

    def get_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetProtectedQueryOutput:
        """Returns query processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_protected_query(
                membership_identifier, protected_query_identifier, request_options=request_options
            ),
        )

    def list_protected_queries(
        self,
        membership_identifier: str,
        *,
        status: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProtectedQueriesOutput:
        """Lists protected queries, sorted by the most recent query.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected query.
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
            self._with_raw_response.list_protected_queries(
                membership_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_protected_query(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedQueriesRequestStartProtectedQuery
            | MembershipsProtectedQueriesRequestStartProtectedQueryDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartProtectedQueryOutput:
        """Creates a protected query that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this query against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_protected_query(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def update_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProtectedQueryOutput:
        """Updates the processing of a currently running query.

        Args:
            membership_identifier: The identifier for a member of a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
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
            self._with_raw_response.update_protected_query(
                membership_identifier, protected_query_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProtectedQueriesWithRawResponse:
        return self._with_raw_response


class AsyncProtectedQueries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProtectedQueriesWithRawResponse(client, server, auth)

    async def get_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProtectedQueryOutput:
        """Returns query processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_protected_query(
                membership_identifier, protected_query_identifier, request_options=request_options
            ),
        )

    async def list_protected_queries(
        self,
        membership_identifier: str,
        *,
        status: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProtectedQueriesOutput:
        """Lists protected queries, sorted by the most recent query.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected query.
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
            await self._with_raw_response.list_protected_queries(
                membership_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_protected_query(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedQueriesRequestStartProtectedQuery
            | MembershipsProtectedQueriesRequestStartProtectedQueryDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartProtectedQueryOutput:
        """Creates a protected query that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this query against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_protected_query(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def update_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProtectedQueryOutput:
        """Updates the processing of a currently running query.

        Args:
            membership_identifier: The identifier for a member of a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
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
            await self._with_raw_response.update_protected_query(
                membership_identifier, protected_query_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProtectedQueriesWithRawResponse:
        return self._with_raw_response


class ProtectedQueriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProtectedQueryOutput, GetProtectedQueryErrorBody]:
        """Returns query processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedQueryIdentifier", protected_query_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProtectedQueryOutput],
            error_mapper=get_protected_query_error_mapper,
            request_options=request_options,
        )

    def list_protected_queries(
        self,
        membership_identifier: str,
        *,
        status: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProtectedQueriesOutput, ListProtectedQueriesErrorBody]:
        """Lists protected queries, sorted by the most recent query.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected query.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedQueries"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProtectedQueriesOutput],
            error_mapper=list_protected_queries_error_mapper,
            request_options=request_options,
        )

    def start_protected_query(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedQueriesRequestStartProtectedQuery
            | MembershipsProtectedQueriesRequestStartProtectedQueryDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProtectedQueryOutput, StartProtectedQueryErrorBody]:
        """Creates a protected query that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this query against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedQueries"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsProtectedQueriesRequestStartProtectedQuery
                    | MembershipsProtectedQueriesRequestStartProtectedQueryDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartProtectedQueryOutput],
            error_mapper=start_protected_query_error_mapper,
            request_options=request_options,
        )

    def update_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProtectedQueryOutput, UpdateProtectedQueryErrorBody]:
        """Updates the processing of a currently running query.

        Args:
            membership_identifier: The identifier for a member of a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedQueryIdentifier", protected_query_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProtectedQueryOutput],
            error_mapper=update_protected_query_error_mapper,
            request_options=request_options,
        )


class AsyncProtectedQueriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProtectedQueryOutput, GetProtectedQueryErrorBody]:
        """Returns query processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedQueryIdentifier", protected_query_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProtectedQueryOutput],
            error_mapper=get_protected_query_error_mapper,
            request_options=request_options,
        )

    async def list_protected_queries(
        self,
        membership_identifier: str,
        *,
        status: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProtectedQueriesOutput, ListProtectedQueriesErrorBody]:
        """Lists protected queries, sorted by the most recent query.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected query.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedQueries"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProtectedQueriesOutput],
            error_mapper=list_protected_queries_error_mapper,
            request_options=request_options,
        )

    async def start_protected_query(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedQueriesRequestStartProtectedQuery
            | MembershipsProtectedQueriesRequestStartProtectedQueryDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProtectedQueryOutput, StartProtectedQueryErrorBody]:
        """Creates a protected query that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this query against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedQueries"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsProtectedQueriesRequestStartProtectedQuery
                    | MembershipsProtectedQueriesRequestStartProtectedQueryDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartProtectedQueryOutput],
            error_mapper=start_protected_query_error_mapper,
            request_options=request_options,
        )

    async def update_protected_query(
        self,
        membership_identifier: str,
        protected_query_identifier: str,
        *,
        body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProtectedQueryOutput, UpdateProtectedQueryErrorBody]:
        """Updates the processing of a currently running query.

        Args:
            membership_identifier: The identifier for a member of a protected query instance.
            protected_query_identifier: The identifier for a protected query instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedQueryIdentifier", protected_query_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProtectedQueryOutput],
            error_mapper=update_protected_query_error_mapper,
            request_options=request_options,
        )
