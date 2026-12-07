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
from ..errors.create_configured_table_association_error import (
    CreateConfiguredTableAssociationErrorBody,
    create_configured_table_association_error_mapper,
)
from ..errors.delete_configured_table_association_error import (
    DeleteConfiguredTableAssociationErrorBody,
    delete_configured_table_association_error_mapper,
)
from ..errors.get_configured_table_association_error import (
    GetConfiguredTableAssociationErrorBody,
    get_configured_table_association_error_mapper,
)
from ..errors.list_configured_table_associations_error import (
    ListConfiguredTableAssociationsErrorBody,
    list_configured_table_associations_error_mapper,
)
from ..errors.update_configured_table_association_error import (
    UpdateConfiguredTableAssociationErrorBody,
    update_configured_table_association_error_mapper,
)
from ..models.create_configured_table_association_output import CreateConfiguredTableAssociationOutput
from ..models.get_configured_table_association_output import GetConfiguredTableAssociationOutput
from ..models.list_configured_table_associations_output import ListConfiguredTableAssociationsOutput
from ..models.memberships_configured_table_associations_request import (
    MembershipsConfiguredTableAssociationsRequest,
    MembershipsConfiguredTableAssociationsRequestDict,
)
from ..models.memberships_configured_table_associations_request_update_configured_table_association import (
    MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation,
    MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict,
)
from ..models.update_configured_table_association_output import UpdateConfiguredTableAssociationOutput
from ..server.server import Server


class Configuredtableassociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfiguredtableassociationsWithRawResponse(client, server, auth)

    def create_configured_table_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAssociationOutput:
        """Creates a configured table association. A configured table association links a configured table with a
        collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                table is associated to the collaboration that this membership belongs to. Currently accepts a membership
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
            self._with_raw_response.create_configured_table_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to be deleted.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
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
            self._with_raw_response.delete_configured_table_association(
                configured_table_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def get_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAssociationOutput:
        """Retrieves a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to retrieve.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configured_table_association(
                configured_table_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def list_configured_table_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfiguredTableAssociationsOutput:
        """Lists configured table associations for a membership.

        Args:
            membership_identifier: A unique identifier for the membership to list configured table associations for.
                Currently accepts the membership ID.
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
            self._with_raw_response.list_configured_table_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
            | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAssociationOutput:
        """Updates a configured table association.

        Args:
            configured_table_association_identifier: The unique identifier for the configured table association to
                update. Currently accepts the configured table association ID.
            membership_identifier: The unique ID for the membership that the configured table association belongs to.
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
            self._with_raw_response.update_configured_table_association(
                configured_table_association_identifier,
                membership_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConfiguredtableassociationsWithRawResponse:
        return self._with_raw_response


class AsyncConfiguredtableassociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfiguredtableassociationsWithRawResponse(client, server, auth)

    async def create_configured_table_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAssociationOutput:
        """Creates a configured table association. A configured table association links a configured table with a
        collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                table is associated to the collaboration that this membership belongs to. Currently accepts a membership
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
            await self._with_raw_response.create_configured_table_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to be deleted.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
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
            await self._with_raw_response.delete_configured_table_association(
                configured_table_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def get_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAssociationOutput:
        """Retrieves a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to retrieve.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configured_table_association(
                configured_table_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def list_configured_table_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfiguredTableAssociationsOutput:
        """Lists configured table associations for a membership.

        Args:
            membership_identifier: A unique identifier for the membership to list configured table associations for.
                Currently accepts the membership ID.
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
            await self._with_raw_response.list_configured_table_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
            | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAssociationOutput:
        """Updates a configured table association.

        Args:
            configured_table_association_identifier: The unique identifier for the configured table association to
                update. Currently accepts the configured table association ID.
            membership_identifier: The unique ID for the membership that the configured table association belongs to.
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
            await self._with_raw_response.update_configured_table_association(
                configured_table_association_identifier,
                membership_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfiguredtableassociationsWithRawResponse:
        return self._with_raw_response


class ConfiguredtableassociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configured_table_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableAssociationOutput, CreateConfiguredTableAssociationErrorBody]:
        """Creates a configured table association. A configured table association links a configured table with a
        collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                table is associated to the collaboration that this membership belongs to. Currently accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/configuredTableAssociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfiguredTableAssociationOutput],
            error_mapper=create_configured_table_association_error_mapper,
            request_options=request_options,
        )

    def delete_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationErrorBody]:
        """Deletes a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to be deleted.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_association_error_mapper,
            request_options=request_options,
        )

    def get_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAssociationOutput, GetConfiguredTableAssociationErrorBody]:
        """Retrieves a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to retrieve.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfiguredTableAssociationOutput],
            error_mapper=get_configured_table_association_error_mapper,
            request_options=request_options,
        )

    def list_configured_table_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredTableAssociationsOutput, ListConfiguredTableAssociationsErrorBody]:
        """Lists configured table associations for a membership.

        Args:
            membership_identifier: A unique identifier for the membership to list configured table associations for.
                Currently accepts the membership ID.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/configuredTableAssociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfiguredTableAssociationsOutput],
            error_mapper=list_configured_table_associations_error_mapper,
            request_options=request_options,
        )

    def update_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
            | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableAssociationOutput, UpdateConfiguredTableAssociationErrorBody]:
        """Updates a configured table association.

        Args:
            configured_table_association_identifier: The unique identifier for the configured table association to
                update. Currently accepts the configured table association ID.
            membership_identifier: The unique ID for the membership that the configured table association belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
                    | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfiguredTableAssociationOutput],
            error_mapper=update_configured_table_association_error_mapper,
            request_options=request_options,
        )


class AsyncConfiguredtableassociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_configured_table_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableAssociationOutput, CreateConfiguredTableAssociationErrorBody]:
        """Creates a configured table association. A configured table association links a configured table with a
        collaboration.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                table is associated to the collaboration that this membership belongs to. Currently accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/configuredTableAssociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfiguredTableAssociationOutput],
            error_mapper=create_configured_table_association_error_mapper,
            request_options=request_options,
        )

    async def delete_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationErrorBody]:
        """Deletes a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to be deleted.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_association_error_mapper,
            request_options=request_options,
        )

    async def get_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAssociationOutput, GetConfiguredTableAssociationErrorBody]:
        """Retrieves a configured table association.

        Args:
            configured_table_association_identifier: The unique ID for the configured table association to retrieve.
                Currently accepts the configured table ID.
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfiguredTableAssociationOutput],
            error_mapper=get_configured_table_association_error_mapper,
            request_options=request_options,
        )

    async def list_configured_table_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredTableAssociationsOutput, ListConfiguredTableAssociationsErrorBody]:
        """Lists configured table associations for a membership.

        Args:
            membership_identifier: A unique identifier for the membership to list configured table associations for.
                Currently accepts the membership ID.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/configuredTableAssociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfiguredTableAssociationsOutput],
            error_mapper=list_configured_table_associations_error_mapper,
            request_options=request_options,
        )

    async def update_configured_table_association(
        self,
        configured_table_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
            | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableAssociationOutput, UpdateConfiguredTableAssociationErrorBody]:
        """Updates a configured table association.

        Args:
            configured_table_association_identifier: The unique identifier for the configured table association to
                update. Currently accepts the configured table association ID.
            membership_identifier: The unique ID for the membership that the configured table association belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}"
            ),
            path_params=[
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation
                    | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfiguredTableAssociationOutput],
            error_mapper=update_configured_table_association_error_mapper,
            request_options=request_options,
        )
