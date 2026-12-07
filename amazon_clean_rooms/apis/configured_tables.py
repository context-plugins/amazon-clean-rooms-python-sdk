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
from ..errors.create_configured_table_error import CreateConfiguredTableErrorBody, create_configured_table_error_mapper
from ..errors.delete_configured_table_error import DeleteConfiguredTableErrorBody, delete_configured_table_error_mapper
from ..errors.get_configured_table_error import GetConfiguredTableErrorBody, get_configured_table_error_mapper
from ..errors.list_configured_tables_error import ListConfiguredTablesErrorBody, list_configured_tables_error_mapper
from ..errors.update_configured_table_error import UpdateConfiguredTableErrorBody, update_configured_table_error_mapper
from ..models.configured_tables_request import ConfiguredTablesRequest, ConfiguredTablesRequestDict
from ..models.configured_tables_request_update_configured_table import (
    ConfiguredTablesRequestUpdateConfiguredTable,
    ConfiguredTablesRequestUpdateConfiguredTableDict,
)
from ..models.create_configured_table_output import CreateConfiguredTableOutput
from ..models.get_configured_table_output import GetConfiguredTableOutput
from ..models.list_configured_tables_output import ListConfiguredTablesOutput
from ..models.update_configured_table_output import UpdateConfiguredTableOutput
from ..server.server import Server


class ConfiguredTables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfiguredTablesWithRawResponse(client, server, auth)

    def create_configured_table(
        self,
        *,
        body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableOutput:
        """Creates a new configured table resource.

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
        return unwrap(self._with_raw_response.create_configured_table(body=body, request_options=request_options))

    def delete_configured_table(
        self, configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to delete.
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
            self._with_raw_response.delete_configured_table(
                configured_table_identifier, request_options=request_options
            ),
        )

    def get_configured_table(
        self, configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConfiguredTableOutput:
        """Retrieves a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configured_table(configured_table_identifier, request_options=request_options)
        )

    def list_configured_tables(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfiguredTablesOutput:
        """Lists configured tables.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_configured_tables(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_configured_table(
        self,
        configured_table_identifier: str,
        *,
        body: (
            ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableOutput:
        """Updates a configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to update. Currently accepts the
                configured table ID.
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
            self._with_raw_response.update_configured_table(
                configured_table_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConfiguredTablesWithRawResponse:
        return self._with_raw_response


class AsyncConfiguredTables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfiguredTablesWithRawResponse(client, server, auth)

    async def create_configured_table(
        self,
        *,
        body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableOutput:
        """Creates a new configured table resource.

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
        return unwrap(await self._with_raw_response.create_configured_table(body=body, request_options=request_options))

    async def delete_configured_table(
        self, configured_table_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to delete.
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
            await self._with_raw_response.delete_configured_table(
                configured_table_identifier, request_options=request_options
            ),
        )

    async def get_configured_table(
        self, configured_table_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConfiguredTableOutput:
        """Retrieves a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configured_table(
                configured_table_identifier, request_options=request_options
            ),
        )

    async def list_configured_tables(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfiguredTablesOutput:
        """Lists configured tables.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_configured_tables(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_configured_table(
        self,
        configured_table_identifier: str,
        *,
        body: (
            ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableOutput:
        """Updates a configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to update. Currently accepts the
                configured table ID.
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
            await self._with_raw_response.update_configured_table(
                configured_table_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfiguredTablesWithRawResponse:
        return self._with_raw_response


class ConfiguredTablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configured_table(
        self,
        *,
        body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableOutput, CreateConfiguredTableErrorBody]:
        """Creates a new configured table resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuredTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfiguredTablesRequest | ConfiguredTablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfiguredTableOutput],
            error_mapper=create_configured_table_error_mapper,
            request_options=request_options,
        )

    def delete_configured_table(
        self, configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableErrorBody]:
        """Deletes a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_error_mapper,
            request_options=request_options,
        )

    def get_configured_table(
        self, configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfiguredTableOutput, GetConfiguredTableErrorBody]:
        """Retrieves a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfiguredTableOutput],
            error_mapper=get_configured_table_error_mapper,
            request_options=request_options,
        )

    def list_configured_tables(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredTablesOutput, ListConfiguredTablesErrorBody]:
        """Lists configured tables.

        Args:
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
            url_template=self._server.default("/configuredTables"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfiguredTablesOutput],
            error_mapper=list_configured_tables_error_mapper,
            request_options=request_options,
        )

    def update_configured_table(
        self,
        configured_table_identifier: str,
        *,
        body: (
            ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableOutput, UpdateConfiguredTableErrorBody]:
        """Updates a configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to update. Currently accepts the
                configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfiguredTableOutput],
            error_mapper=update_configured_table_error_mapper,
            request_options=request_options,
        )


class AsyncConfiguredTablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_configured_table(
        self,
        *,
        body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableOutput, CreateConfiguredTableErrorBody]:
        """Creates a new configured table resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuredTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfiguredTablesRequest | ConfiguredTablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfiguredTableOutput],
            error_mapper=create_configured_table_error_mapper,
            request_options=request_options,
        )

    async def delete_configured_table(
        self, configured_table_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableErrorBody]:
        """Deletes a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_error_mapper,
            request_options=request_options,
        )

    async def get_configured_table(
        self, configured_table_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfiguredTableOutput, GetConfiguredTableErrorBody]:
        """Retrieves a configured table.

        Args:
            configured_table_identifier: The unique ID for the configured table to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfiguredTableOutput],
            error_mapper=get_configured_table_error_mapper,
            request_options=request_options,
        )

    async def list_configured_tables(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredTablesOutput, ListConfiguredTablesErrorBody]:
        """Lists configured tables.

        Args:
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
            url_template=self._server.default("/configuredTables"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfiguredTablesOutput],
            error_mapper=list_configured_tables_error_mapper,
            request_options=request_options,
        )

    async def update_configured_table(
        self,
        configured_table_identifier: str,
        *,
        body: (
            ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableOutput, UpdateConfiguredTableErrorBody]:
        """Updates a configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to update. Currently accepts the
                configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfiguredTableOutput],
            error_mapper=update_configured_table_error_mapper,
            request_options=request_options,
        )
