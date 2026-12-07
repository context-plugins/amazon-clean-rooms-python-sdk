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
from ..errors.create_configured_audience_model_association_error import (
    CreateConfiguredAudienceModelAssociationErrorBody,
    create_configured_audience_model_association_error_mapper,
)
from ..errors.delete_configured_audience_model_association_error import (
    DeleteConfiguredAudienceModelAssociationErrorBody,
    delete_configured_audience_model_association_error_mapper,
)
from ..errors.get_collaboration_configured_audience_model_association_error import (
    GetCollaborationConfiguredAudienceModelAssociationErrorBody,
    get_collaboration_configured_audience_model_association_error_mapper,
)
from ..errors.get_configured_audience_model_association_error import (
    GetConfiguredAudienceModelAssociationErrorBody,
    get_configured_audience_model_association_error_mapper,
)
from ..errors.list_collaboration_configured_audience_model_associations_error import (
    ListCollaborationConfiguredAudienceModelAssociationsErrorBody,
    list_collaboration_configured_audience_model_associations_error_mapper,
)
from ..errors.list_configured_audience_model_associations_error import (
    ListConfiguredAudienceModelAssociationsErrorBody,
    list_configured_audience_model_associations_error_mapper,
)
from ..errors.update_configured_audience_model_association_error import (
    UpdateConfiguredAudienceModelAssociationErrorBody,
    update_configured_audience_model_association_error_mapper,
)
from ..models.create_configured_audience_model_association_output import CreateConfiguredAudienceModelAssociationOutput
from ..models.get_collaboration_configured_audience_model_association_output import (
    GetCollaborationConfiguredAudienceModelAssociationOutput,
)
from ..models.get_configured_audience_model_association_output import GetConfiguredAudienceModelAssociationOutput
from ..models.list_collaboration_configured_audience_model_associations_output import (
    ListCollaborationConfiguredAudienceModelAssociationsOutput,
)
from ..models.list_configured_audience_model_associations_output import ListConfiguredAudienceModelAssociationsOutput
from ..models.memberships_configuredaudiencemodelassociations_request import (
    MembershipsConfiguredaudiencemodelassociationsRequest,
    MembershipsConfiguredaudiencemodelassociationsRequestDict,
)
from ..models.memberships_configuredaudiencemodelassociations_request_update_configured_audience_model_association import (
    MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation,
    MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict,
)
from ..models.update_configured_audience_model_association_output import UpdateConfiguredAudienceModelAssociationOutput
from ..server.server import Server


class Configuredaudiencemodelassociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfiguredaudiencemodelassociationsWithRawResponse(client, server, auth)

    def create_configured_audience_model_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequest
            | MembershipsConfiguredaudiencemodelassociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfiguredAudienceModelAssociationOutput:
        """Provides the details necessary to create a configured audience model association.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                audience model is associated to the collaboration that this membership belongs to. Accepts a membership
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
            self._with_raw_response.create_configured_audience_model_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Provides the information necessary to delete a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier of the configured audience model
                association that you want to delete.
            membership_identifier: A unique identifier of the membership that contains the audience model association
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
            self._with_raw_response.delete_configured_audience_model_association(
                configured_audience_model_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def get_collaboration_configured_audience_model_association(
        self,
        collaboration_identifier: str,
        configured_audience_model_association_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCollaborationConfiguredAudienceModelAssociationOutput:
        """Retrieves a configured audience model association within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration_configured_audience_model_association(
                collaboration_identifier,
                configured_audience_model_association_identifier,
                request_options=request_options,
            ),
        )

    def get_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfiguredAudienceModelAssociationOutput:
        """Returns information about a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            membership_identifier: A unique identifier for the membership that contains the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configured_audience_model_association(
                configured_audience_model_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    def list_collaboration_configured_audience_model_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationConfiguredAudienceModelAssociationsOutput:
        """Lists configured audience model associations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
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
            self._with_raw_response.list_collaboration_configured_audience_model_associations(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_configured_audience_model_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfiguredAudienceModelAssociationsOutput:
        """Lists information about requested configured audience model associations.

        Args:
            membership_identifier: A unique identifier for a membership that contains the configured audience model
                associations that you want to retrieve.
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
            self._with_raw_response.list_configured_audience_model_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
            | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredAudienceModelAssociationOutput:
        """Provides the details necessary to update a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to update.
            membership_identifier: A unique identifier of the membership that contains the configured audience model
                association that you want to update.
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
            self._with_raw_response.update_configured_audience_model_association(
                configured_audience_model_association_identifier,
                membership_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConfiguredaudiencemodelassociationsWithRawResponse:
        return self._with_raw_response


class AsyncConfiguredaudiencemodelassociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfiguredaudiencemodelassociationsWithRawResponse(client, server, auth)

    async def create_configured_audience_model_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequest
            | MembershipsConfiguredaudiencemodelassociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfiguredAudienceModelAssociationOutput:
        """Provides the details necessary to create a configured audience model association.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                audience model is associated to the collaboration that this membership belongs to. Accepts a membership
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
            await self._with_raw_response.create_configured_audience_model_association(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Provides the information necessary to delete a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier of the configured audience model
                association that you want to delete.
            membership_identifier: A unique identifier of the membership that contains the audience model association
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
            await self._with_raw_response.delete_configured_audience_model_association(
                configured_audience_model_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def get_collaboration_configured_audience_model_association(
        self,
        collaboration_identifier: str,
        configured_audience_model_association_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCollaborationConfiguredAudienceModelAssociationOutput:
        """Retrieves a configured audience model association within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration_configured_audience_model_association(
                collaboration_identifier,
                configured_audience_model_association_identifier,
                request_options=request_options,
            ),
        )

    async def get_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfiguredAudienceModelAssociationOutput:
        """Returns information about a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            membership_identifier: A unique identifier for the membership that contains the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configured_audience_model_association(
                configured_audience_model_association_identifier, membership_identifier, request_options=request_options
            ),
        )

    async def list_collaboration_configured_audience_model_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationConfiguredAudienceModelAssociationsOutput:
        """Lists configured audience model associations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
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
            await self._with_raw_response.list_collaboration_configured_audience_model_associations(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_configured_audience_model_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfiguredAudienceModelAssociationsOutput:
        """Lists information about requested configured audience model associations.

        Args:
            membership_identifier: A unique identifier for a membership that contains the configured audience model
                associations that you want to retrieve.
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
            await self._with_raw_response.list_configured_audience_model_associations(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
            | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredAudienceModelAssociationOutput:
        """Provides the details necessary to update a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to update.
            membership_identifier: A unique identifier of the membership that contains the configured audience model
                association that you want to update.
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
            await self._with_raw_response.update_configured_audience_model_association(
                configured_audience_model_association_identifier,
                membership_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfiguredaudiencemodelassociationsWithRawResponse:
        return self._with_raw_response


class ConfiguredaudiencemodelassociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configured_audience_model_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequest
            | MembershipsConfiguredaudiencemodelassociationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredAudienceModelAssociationOutput, CreateConfiguredAudienceModelAssociationErrorBody]:
        """Provides the details necessary to create a configured audience model association.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                audience model is associated to the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredaudiencemodelassociationsRequest
                    | MembershipsConfiguredaudiencemodelassociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfiguredAudienceModelAssociationOutput],
            error_mapper=create_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    def delete_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredAudienceModelAssociationErrorBody]:
        """Provides the information necessary to delete a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier of the configured audience model
                association that you want to delete.
            membership_identifier: A unique identifier of the membership that contains the audience model association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    def get_collaboration_configured_audience_model_association(
        self,
        collaboration_identifier: str,
        configured_audience_model_association_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetCollaborationConfiguredAudienceModelAssociationOutput,
        GetCollaborationConfiguredAudienceModelAssociationErrorBody,
    ]:
        """Retrieves a configured audience model association within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationConfiguredAudienceModelAssociationOutput],
            error_mapper=get_collaboration_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    def get_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredAudienceModelAssociationOutput, GetConfiguredAudienceModelAssociationErrorBody]:
        """Returns information about a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            membership_identifier: A unique identifier for the membership that contains the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfiguredAudienceModelAssociationOutput],
            error_mapper=get_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_configured_audience_model_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCollaborationConfiguredAudienceModelAssociationsOutput,
        ListCollaborationConfiguredAudienceModelAssociationsErrorBody,
    ]:
        """Lists configured audience model associations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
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
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationConfiguredAudienceModelAssociationsOutput],
            error_mapper=list_collaboration_configured_audience_model_associations_error_mapper,
            request_options=request_options,
        )

    def list_configured_audience_model_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredAudienceModelAssociationsOutput, ListConfiguredAudienceModelAssociationsErrorBody]:
        """Lists information about requested configured audience model associations.

        Args:
            membership_identifier: A unique identifier for a membership that contains the configured audience model
                associations that you want to retrieve.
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
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfiguredAudienceModelAssociationsOutput],
            error_mapper=list_configured_audience_model_associations_error_mapper,
            request_options=request_options,
        )

    def update_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
            | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredAudienceModelAssociationOutput, UpdateConfiguredAudienceModelAssociationErrorBody]:
        """Provides the details necessary to update a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to update.
            membership_identifier: A unique identifier of the membership that contains the configured audience model
                association that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
                    | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfiguredAudienceModelAssociationOutput],
            error_mapper=update_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )


class AsyncConfiguredaudiencemodelassociationsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_configured_audience_model_association(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequest
            | MembershipsConfiguredaudiencemodelassociationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredAudienceModelAssociationOutput, CreateConfiguredAudienceModelAssociationErrorBody]:
        """Provides the details necessary to create a configured audience model association.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The configured
                audience model is associated to the collaboration that this membership belongs to. Accepts a membership
                ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredaudiencemodelassociationsRequest
                    | MembershipsConfiguredaudiencemodelassociationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfiguredAudienceModelAssociationOutput],
            error_mapper=create_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    async def delete_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredAudienceModelAssociationErrorBody]:
        """Provides the information necessary to delete a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier of the configured audience model
                association that you want to delete.
            membership_identifier: A unique identifier of the membership that contains the audience model association
                that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration_configured_audience_model_association(
        self,
        collaboration_identifier: str,
        configured_audience_model_association_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetCollaborationConfiguredAudienceModelAssociationOutput,
        GetCollaborationConfiguredAudienceModelAssociationErrorBody,
    ]:
        """Retrieves a configured audience model association within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationConfiguredAudienceModelAssociationOutput],
            error_mapper=get_collaboration_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    async def get_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredAudienceModelAssociationOutput, GetConfiguredAudienceModelAssociationErrorBody]:
        """Returns information about a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to retrieve.
            membership_identifier: A unique identifier for the membership that contains the configured audience model
                association that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfiguredAudienceModelAssociationOutput],
            error_mapper=get_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_configured_audience_model_associations(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCollaborationConfiguredAudienceModelAssociationsOutput,
        ListCollaborationConfiguredAudienceModelAssociationsErrorBody,
    ]:
        """Lists configured audience model associations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the configured audience model
                association belongs to. Accepts a collaboration ID.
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
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationConfiguredAudienceModelAssociationsOutput],
            error_mapper=list_collaboration_configured_audience_model_associations_error_mapper,
            request_options=request_options,
        )

    async def list_configured_audience_model_associations(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfiguredAudienceModelAssociationsOutput, ListConfiguredAudienceModelAssociationsErrorBody]:
        """Lists information about requested configured audience model associations.

        Args:
            membership_identifier: A unique identifier for a membership that contains the configured audience model
                associations that you want to retrieve.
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
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations"
            ),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfiguredAudienceModelAssociationsOutput],
            error_mapper=list_configured_audience_model_associations_error_mapper,
            request_options=request_options,
        )

    async def update_configured_audience_model_association(
        self,
        configured_audience_model_association_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
            | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredAudienceModelAssociationOutput, UpdateConfiguredAudienceModelAssociationErrorBody]:
        """Provides the details necessary to update a configured audience model association.

        Args:
            configured_audience_model_association_identifier: A unique identifier for the configured audience model
                association that you want to update.
            membership_identifier: A unique identifier of the membership that contains the configured audience model
                association that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}",
            ),
            path_params=[
                param[str](
                    "configuredAudienceModelAssociationIdentifier", configured_audience_model_association_identifier
                ),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation
                    | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfiguredAudienceModelAssociationOutput],
            error_mapper=update_configured_audience_model_association_error_mapper,
            request_options=request_options,
        )
