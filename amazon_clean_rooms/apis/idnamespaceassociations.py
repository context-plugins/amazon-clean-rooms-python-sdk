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
from ..errors.create_id_namespace_association_error import (
    CreateIdNamespaceAssociationErrorBody,
    create_id_namespace_association_error_mapper,
)
from ..errors.delete_id_namespace_association_error import (
    DeleteIdNamespaceAssociationErrorBody,
    delete_id_namespace_association_error_mapper,
)
from ..errors.get_collaboration_id_namespace_association_error import (
    GetCollaborationIdNamespaceAssociationErrorBody,
    get_collaboration_id_namespace_association_error_mapper,
)
from ..errors.get_id_namespace_association_error import (
    GetIdNamespaceAssociationErrorBody,
    get_id_namespace_association_error_mapper,
)
from ..errors.list_collaboration_id_namespace_associations_error import (
    ListCollaborationIdNamespaceAssociationsErrorBody,
    list_collaboration_id_namespace_associations_error_mapper,
)
from ..errors.list_id_namespace_associations_error import (
    ListIdNamespaceAssociationsErrorBody,
    list_id_namespace_associations_error_mapper,
)
from ..errors.update_id_namespace_association_error import (
    UpdateIdNamespaceAssociationErrorBody,
    update_id_namespace_association_error_mapper,
)
from ..models.create_id_namespace_association_output import CreateIdNamespaceAssociationOutput
from ..models.get_collaboration_id_namespace_association_output import GetCollaborationIdNamespaceAssociationOutput
from ..models.get_id_namespace_association_output import GetIdNamespaceAssociationOutput
from ..models.list_collaboration_id_namespace_associations_output import ListCollaborationIdNamespaceAssociationsOutput
from ..models.list_id_namespace_associations_output import ListIdNamespaceAssociationsOutput
from ..models.memberships_idnamespaceassociations_request import (
    MembershipsIdnamespaceassociationsRequest,
    MembershipsIdnamespaceassociationsRequestDict,
)
from ..models.memberships_idnamespaceassociations_request_update_id_namespace_association import (
    MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation,
    MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict,
)
from ..models.update_id_namespace_association_output import UpdateIdNamespaceAssociationOutput
from ..server.server import Server


class Idnamespaceassociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdnamespaceassociationsWithRawResponse(client, server, auth)

    def create_id_namespace_association(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIdNamespaceAssociationOutput:
        """Creates an ID namespace association.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association.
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
            self._with_raw_response.create_id_namespace_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                delete.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def get_collaboration_id_namespace_association(
        self,
        collaboration_identifier: str,
        id_namespace_association_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCollaborationIdNamespaceAssociationOutput:
        """Retrieves an ID namespace association from a specific collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                association that you want to retrieve.
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration_id_namespace_association(
                collaboration_identifier, id_namespace_association_identifier, request_options=request_options
            ),
        )

    def get_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIdNamespaceAssociationOutput:
        """Retrieves an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def list_collaboration_id_namespace_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationIdNamespaceAssociationsOutput:
        """Returns a list of the ID namespace associations in a collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                associations that you want to retrieve.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.&gt;
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_collaboration_id_namespace_associations(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_id_namespace_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdNamespaceAssociationsOutput:
        """Returns a list of ID namespace associations.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to view.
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
            self._with_raw_response.list_id_namespace_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
            | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIdNamespaceAssociationOutput:
        """Provides the details that are necessary to update an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                update.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to update.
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
            self._with_raw_response.update_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IdnamespaceassociationsWithRawResponse:
        return self._with_raw_response


class AsyncIdnamespaceassociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdnamespaceassociationsWithRawResponse(client, server, auth)

    async def create_id_namespace_association(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIdNamespaceAssociationOutput:
        """Creates an ID namespace association.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association.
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
            await self._with_raw_response.create_id_namespace_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                delete.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def get_collaboration_id_namespace_association(
        self,
        collaboration_identifier: str,
        id_namespace_association_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCollaborationIdNamespaceAssociationOutput:
        """Retrieves an ID namespace association from a specific collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                association that you want to retrieve.
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration_id_namespace_association(
                collaboration_identifier, id_namespace_association_identifier, request_options=request_options
            ),
        )

    async def get_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIdNamespaceAssociationOutput:
        """Retrieves an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def list_collaboration_id_namespace_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationIdNamespaceAssociationsOutput:
        """Returns a list of the ID namespace associations in a collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                associations that you want to retrieve.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.&gt;
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_collaboration_id_namespace_associations(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_id_namespace_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdNamespaceAssociationsOutput:
        """Returns a list of ID namespace associations.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to view.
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
            await self._with_raw_response.list_id_namespace_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
            | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIdNamespaceAssociationOutput:
        """Provides the details that are necessary to update an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                update.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to update.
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
            await self._with_raw_response.update_id_namespace_association(
                id_namespace_association_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdnamespaceassociationsWithRawResponse:
        return self._with_raw_response


class IdnamespaceassociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_id_namespace_association(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdNamespaceAssociationOutput, CreateIdNamespaceAssociationErrorBody]:
        """Creates an ID namespace association.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIdNamespaceAssociationOutput],
            error_mapper=create_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    def delete_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdNamespaceAssociationErrorBody]:
        """Deletes an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                delete.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    def get_collaboration_id_namespace_association(
        self,
        collaboration_identifier: str,
        id_namespace_association_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationIdNamespaceAssociationOutput, GetCollaborationIdNamespaceAssociationErrorBody]:
        """Retrieves an ID namespace association from a specific collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                association that you want to retrieve.
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationIdNamespaceAssociationOutput],
            error_mapper=get_collaboration_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    def get_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIdNamespaceAssociationOutput, GetIdNamespaceAssociationErrorBody]:
        """Retrieves an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdNamespaceAssociationOutput],
            error_mapper=get_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_id_namespace_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationIdNamespaceAssociationsOutput, ListCollaborationIdNamespaceAssociationsErrorBody]:
        """Returns a list of the ID namespace associations in a collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                associations that you want to retrieve.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.&gt;
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationIdNamespaceAssociationsOutput],
            error_mapper=list_collaboration_id_namespace_associations_error_mapper,
            request_options=request_options,
        )

    def list_id_namespace_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdNamespaceAssociationsOutput, ListIdNamespaceAssociationsErrorBody]:
        """Returns a list of ID namespace associations.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdNamespaceAssociationsOutput],
            error_mapper=list_id_namespace_associations_error_mapper,
            request_options=request_options,
        )

    def update_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
            | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdNamespaceAssociationOutput, UpdateIdNamespaceAssociationErrorBody]:
        """Provides the details that are necessary to update an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                update.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
                    | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIdNamespaceAssociationOutput],
            error_mapper=update_id_namespace_association_error_mapper,
            request_options=request_options,
        )


class AsyncIdnamespaceassociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_id_namespace_association(
        self,
        membership_identifier: str,
        *,
        body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdNamespaceAssociationOutput, CreateIdNamespaceAssociationErrorBody]:
        """Creates an ID namespace association.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIdNamespaceAssociationOutput],
            error_mapper=create_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    async def delete_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdNamespaceAssociationErrorBody]:
        """Deletes an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                delete.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration_id_namespace_association(
        self,
        collaboration_identifier: str,
        id_namespace_association_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationIdNamespaceAssociationOutput, GetCollaborationIdNamespaceAssociationErrorBody]:
        """Retrieves an ID namespace association from a specific collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                association that you want to retrieve.
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationIdNamespaceAssociationOutput],
            error_mapper=get_collaboration_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    async def get_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIdNamespaceAssociationOutput, GetIdNamespaceAssociationErrorBody]:
        """Retrieves an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                retrieve.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdNamespaceAssociationOutput],
            error_mapper=get_id_namespace_association_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_id_namespace_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationIdNamespaceAssociationsOutput, ListCollaborationIdNamespaceAssociationsErrorBody]:
        """Returns a list of the ID namespace associations in a collaboration.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the ID namespace
                associations that you want to retrieve.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.&gt;
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationIdNamespaceAssociationsOutput],
            error_mapper=list_collaboration_id_namespace_associations_error_mapper,
            request_options=request_options,
        )

    async def list_id_namespace_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdNamespaceAssociationsOutput, ListIdNamespaceAssociationsErrorBody]:
        """Returns a list of ID namespace associations.

        Args:
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to view.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum size of the results that is returned per call. Service chooses a default if it has
                not been set. Service may return a nextToken even if the maximum results has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/idnamespaceassociations"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdNamespaceAssociationsOutput],
            error_mapper=list_id_namespace_associations_error_mapper,
            request_options=request_options,
        )

    async def update_id_namespace_association(
        self,
        id_namespace_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
            | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdNamespaceAssociationOutput, UpdateIdNamespaceAssociationErrorBody]:
        """Provides the details that are necessary to update an ID namespace association.

        Args:
            id_namespace_association_identifier: The unique identifier of the ID namespace association that you want to
                update.
            membership_identifier: The unique identifier of the membership that contains the ID namespace association
                that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}"
            ),
            path_params=[
                param[str]("idNamespaceAssociationIdentifier", id_namespace_association_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation
                    | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIdNamespaceAssociationOutput],
            error_mapper=update_id_namespace_association_error_mapper,
            request_options=request_options,
        )
