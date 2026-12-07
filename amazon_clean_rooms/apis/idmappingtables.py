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
from ..errors.create_id_mapping_table_error import CreateIdMappingTableErrorBody, create_id_mapping_table_error_mapper
from ..errors.delete_id_mapping_table_error import DeleteIdMappingTableErrorBody, delete_id_mapping_table_error_mapper
from ..errors.get_id_mapping_table_error import GetIdMappingTableErrorBody, get_id_mapping_table_error_mapper
from ..errors.list_id_mapping_tables_error import ListIdMappingTablesErrorBody, list_id_mapping_tables_error_mapper
from ..errors.update_id_mapping_table_error import UpdateIdMappingTableErrorBody, update_id_mapping_table_error_mapper
from ..models.create_id_mapping_table_output import CreateIdMappingTableOutput
from ..models.get_id_mapping_table_output import GetIdMappingTableOutput
from ..models.list_id_mapping_tables_output import ListIdMappingTablesOutput
from ..models.memberships_idmappingtables_request import (
    MembershipsIdmappingtablesRequest,
    MembershipsIdmappingtablesRequestDict,
)
from ..models.memberships_idmappingtables_request_update_id_mapping_table import (
    MembershipsIdmappingtablesRequestUpdateIdMappingTable,
    MembershipsIdmappingtablesRequestUpdateIdMappingTableDict,
)
from ..models.update_id_mapping_table_output import UpdateIdMappingTableOutput
from ..server.server import Server


class Idmappingtables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdmappingtablesWithRawResponse(client, server, auth)

    def create_id_mapping_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIdMappingTableOutput:
        """Creates an ID mapping table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping table.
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
            self._with_raw_response.create_id_mapping_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to delete.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    def get_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIdMappingTableOutput:
        """Retrieves an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table identifier that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    def list_id_mapping_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdMappingTablesOutput:
        """Returns a list of ID mapping tables.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping tables that you
                want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_id_mapping_tables(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdmappingtablesRequestUpdateIdMappingTable
            | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIdMappingTableOutput:
        """Provides the details that are necessary to update an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to update.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to update.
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
            self._with_raw_response.update_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IdmappingtablesWithRawResponse:
        return self._with_raw_response


class AsyncIdmappingtables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdmappingtablesWithRawResponse(client, server, auth)

    async def create_id_mapping_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIdMappingTableOutput:
        """Creates an ID mapping table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping table.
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
            await self._with_raw_response.create_id_mapping_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to delete.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def get_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIdMappingTableOutput:
        """Retrieves an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table identifier that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def list_id_mapping_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdMappingTablesOutput:
        """Returns a list of ID mapping tables.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping tables that you
                want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_id_mapping_tables(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdmappingtablesRequestUpdateIdMappingTable
            | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIdMappingTableOutput:
        """Provides the details that are necessary to update an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to update.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to update.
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
            await self._with_raw_response.update_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdmappingtablesWithRawResponse:
        return self._with_raw_response


class IdmappingtablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_id_mapping_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdMappingTableOutput, CreateIdMappingTableErrorBody]:
        """Creates an ID mapping table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idmappingtables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIdMappingTableOutput],
            error_mapper=create_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    def delete_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdMappingTableErrorBody]:
        """Deletes an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to delete.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    def get_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIdMappingTableOutput, GetIdMappingTableErrorBody]:
        """Retrieves an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table identifier that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdMappingTableOutput],
            error_mapper=get_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    def list_id_mapping_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingTablesOutput, ListIdMappingTablesErrorBody]:
        """Returns a list of ID mapping tables.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping tables that you
                want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idmappingtables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdMappingTablesOutput],
            error_mapper=list_id_mapping_tables_error_mapper,
            request_options=request_options,
        )

    def update_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdmappingtablesRequestUpdateIdMappingTable
            | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdMappingTableOutput, UpdateIdMappingTableErrorBody]:
        """Provides the details that are necessary to update an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to update.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIdmappingtablesRequestUpdateIdMappingTable
                    | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIdMappingTableOutput],
            error_mapper=update_id_mapping_table_error_mapper,
            request_options=request_options,
        )


class AsyncIdmappingtablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_id_mapping_table(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdMappingTableOutput, CreateIdMappingTableErrorBody]:
        """Creates an ID mapping table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idmappingtables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIdMappingTableOutput],
            error_mapper=create_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    async def delete_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdMappingTableErrorBody]:
        """Deletes an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to delete.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    async def get_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIdMappingTableOutput, GetIdMappingTableErrorBody]:
        """Retrieves an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table identifier that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdMappingTableOutput],
            error_mapper=get_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    async def list_id_mapping_tables(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingTablesOutput, ListIdMappingTablesErrorBody]:
        """Returns a list of ID mapping tables.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID mapping tables that you
                want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idmappingtables"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdMappingTablesOutput],
            error_mapper=list_id_mapping_tables_error_mapper,
            request_options=request_options,
        )

    async def update_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdmappingtablesRequestUpdateIdMappingTable
            | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdMappingTableOutput, UpdateIdMappingTableErrorBody]:
        """Provides the details that are necessary to update an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to update.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIdmappingtablesRequestUpdateIdMappingTable
                    | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIdMappingTableOutput],
            error_mapper=update_id_mapping_table_error_mapper,
            request_options=request_options,
        )
