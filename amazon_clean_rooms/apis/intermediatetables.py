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
from ..errors.create_intermediate_table_error import (
    CreateIntermediateTableErrorBody,
    create_intermediate_table_error_mapper,
)
from ..errors.delete_intermediate_table_error import (
    DeleteIntermediateTableErrorBody,
    delete_intermediate_table_error_mapper,
)
from ..errors.get_intermediate_table_error import GetIntermediateTableErrorBody, get_intermediate_table_error_mapper
from ..errors.list_intermediate_tables_error import (
    ListIntermediateTablesErrorBody,
    list_intermediate_tables_error_mapper,
)
from ..errors.update_intermediate_table_error import (
    UpdateIntermediateTableErrorBody,
    update_intermediate_table_error_mapper,
)
from ..models.create_intermediate_table_output import CreateIntermediateTableOutput
from ..models.get_intermediate_table_output import GetIntermediateTableOutput
from ..models.list_intermediate_tables_output import ListIntermediateTablesOutput
from ..models.memberships_intermediate_tables_request import (
    MembershipsIntermediateTablesRequest,
    MembershipsIntermediateTablesRequestDict,
)
from ..models.memberships_intermediate_tables_request_update_intermediate_table import (
    MembershipsIntermediateTablesRequestUpdateIntermediateTable,
    MembershipsIntermediateTablesRequestUpdateIntermediateTableDict,
)
from ..models.update_intermediate_table_output import UpdateIntermediateTableOutput
from ..server.server import Server


class Intermediatetables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntermediatetablesWithRawResponse(client, server, auth)

    def create_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntermediateTableOutput:
        """Creates an intermediate table in a membership. The intermediate table is owned by the member with the
        CAN_QUERY ability. To populate the table with results, use PopulateIntermediateTable.

        Args:
            membership_identifier: The unique identifier of the membership where the intermediate table is created.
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
            self._with_raw_response.create_intermediate_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_intermediate_table(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table to delete.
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
            self._with_raw_response.delete_intermediate_table(
                membership_identifier, intermediate_table_identifier, request_options=request_options
            ),
        )

    def get_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntermediateTableOutput:
        """Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table
        dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call
        this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to retrieve.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_intermediate_table(
                intermediate_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    def list_intermediate_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIntermediateTablesOutput:
        """Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that
        the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership for which to list intermediate tables.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_intermediate_tables(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesRequestUpdateIntermediateTable
            | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIntermediateTableOutput:
        """Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing
        columns. Only the intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to update.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_intermediate_table(
                intermediate_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IntermediatetablesWithRawResponse:
        return self._with_raw_response


class AsyncIntermediatetables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntermediatetablesWithRawResponse(client, server, auth)

    async def create_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntermediateTableOutput:
        """Creates an intermediate table in a membership. The intermediate table is owned by the member with the
        CAN_QUERY ability. To populate the table with results, use PopulateIntermediateTable.

        Args:
            membership_identifier: The unique identifier of the membership where the intermediate table is created.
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
            await self._with_raw_response.create_intermediate_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_intermediate_table(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table to delete.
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
            await self._with_raw_response.delete_intermediate_table(
                membership_identifier, intermediate_table_identifier, request_options=request_options
            ),
        )

    async def get_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntermediateTableOutput:
        """Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table
        dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call
        this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to retrieve.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_intermediate_table(
                intermediate_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def list_intermediate_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIntermediateTablesOutput:
        """Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that
        the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership for which to list intermediate tables.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_intermediate_tables(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesRequestUpdateIntermediateTable
            | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIntermediateTableOutput:
        """Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing
        columns. Only the intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to update.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_intermediate_table(
                intermediate_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntermediatetablesWithRawResponse:
        return self._with_raw_response


class IntermediatetablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntermediateTableOutput, CreateIntermediateTableErrorBody]:
        """Creates an intermediate table in a membership. The intermediate table is owned by the member with the
        CAN_QUERY ability. To populate the table with results, use PopulateIntermediateTable.

        Args:
            membership_identifier: The unique identifier of the membership where the intermediate table is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/intermediateTables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntermediateTableOutput],
            error_mapper=create_intermediate_table_error_mapper,
            request_options=request_options,
        )

    def delete_intermediate_table(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIntermediateTableErrorBody]:
        """Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_intermediate_table_error_mapper,
            request_options=request_options,
        )

    def get_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntermediateTableOutput, GetIntermediateTableErrorBody]:
        """Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table
        dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call
        this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to retrieve.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntermediateTableOutput],
            error_mapper=get_intermediate_table_error_mapper,
            request_options=request_options,
        )

    def list_intermediate_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntermediateTablesOutput, ListIntermediateTablesErrorBody]:
        """Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that
        the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership for which to list intermediate tables.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/intermediateTables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIntermediateTablesOutput],
            error_mapper=list_intermediate_tables_error_mapper,
            request_options=request_options,
        )

    def update_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesRequestUpdateIntermediateTable
            | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntermediateTableOutput, UpdateIntermediateTableErrorBody]:
        """Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing
        columns. Only the intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to update.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesRequestUpdateIntermediateTable
                    | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIntermediateTableOutput],
            error_mapper=update_intermediate_table_error_mapper,
            request_options=request_options,
        )


class AsyncIntermediatetablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntermediateTableOutput, CreateIntermediateTableErrorBody]:
        """Creates an intermediate table in a membership. The intermediate table is owned by the member with the
        CAN_QUERY ability. To populate the table with results, use PopulateIntermediateTable.

        Args:
            membership_identifier: The unique identifier of the membership where the intermediate table is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/intermediateTables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntermediateTableOutput],
            error_mapper=create_intermediate_table_error_mapper,
            request_options=request_options,
        )

    async def delete_intermediate_table(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIntermediateTableErrorBody]:
        """Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_intermediate_table_error_mapper,
            request_options=request_options,
        )

    async def get_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntermediateTableOutput, GetIntermediateTableErrorBody]:
        """Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table
        dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call
        this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to retrieve.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntermediateTableOutput],
            error_mapper=get_intermediate_table_error_mapper,
            request_options=request_options,
        )

    async def list_intermediate_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntermediateTablesOutput, ListIntermediateTablesErrorBody]:
        """Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that
        the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership for which to list intermediate tables.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/intermediateTables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIntermediateTablesOutput],
            error_mapper=list_intermediate_tables_error_mapper,
            request_options=request_options,
        )

    async def update_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesRequestUpdateIntermediateTable
            | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntermediateTableOutput, UpdateIntermediateTableErrorBody]:
        """Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing
        columns. Only the intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to update.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesRequestUpdateIntermediateTable
                    | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIntermediateTableOutput],
            error_mapper=update_intermediate_table_error_mapper,
            request_options=request_options,
        )
