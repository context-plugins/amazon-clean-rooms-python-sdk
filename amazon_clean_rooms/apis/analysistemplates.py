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
from ..errors.create_analysis_template_error import (
    CreateAnalysisTemplateErrorBody,
    create_analysis_template_error_mapper,
)
from ..errors.delete_analysis_template_error import (
    DeleteAnalysisTemplateErrorBody,
    delete_analysis_template_error_mapper,
)
from ..errors.get_analysis_template_error import GetAnalysisTemplateErrorBody, get_analysis_template_error_mapper
from ..errors.get_collaboration_analysis_template_error import (
    GetCollaborationAnalysisTemplateErrorBody,
    get_collaboration_analysis_template_error_mapper,
)
from ..errors.list_analysis_templates_error import ListAnalysisTemplatesErrorBody, list_analysis_templates_error_mapper
from ..errors.list_collaboration_analysis_templates_error import (
    ListCollaborationAnalysisTemplatesErrorBody,
    list_collaboration_analysis_templates_error_mapper,
)
from ..errors.update_analysis_template_error import (
    UpdateAnalysisTemplateErrorBody,
    update_analysis_template_error_mapper,
)
from ..models.create_analysis_template_output import CreateAnalysisTemplateOutput
from ..models.get_analysis_template_output import GetAnalysisTemplateOutput
from ..models.get_collaboration_analysis_template_output import GetCollaborationAnalysisTemplateOutput
from ..models.list_analysis_templates_output import ListAnalysisTemplatesOutput
from ..models.list_collaboration_analysis_templates_output import ListCollaborationAnalysisTemplatesOutput
from ..models.memberships_analysistemplates_request import (
    MembershipsAnalysistemplatesRequest,
    MembershipsAnalysistemplatesRequestDict,
)
from ..models.memberships_analysistemplates_request_update_analysis_template import (
    MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate,
    MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict,
)
from ..models.update_analysis_template_output import UpdateAnalysisTemplateOutput
from ..server.server import Server


class Analysistemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalysistemplatesWithRawResponse(client, server, auth)

    def create_analysis_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAnalysisTemplateOutput:
        """Creates a new analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            self._with_raw_response.create_analysis_template(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def delete_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_analysis_template(
                membership_identifier, analysis_template_identifier, request_options=request_options
            ),
        )

    def get_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAnalysisTemplateOutput:
        """Retrieves an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_analysis_template(
                membership_identifier, analysis_template_identifier, request_options=request_options
            ),
        )

    def get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        analysis_template_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCollaborationAnalysisTemplateOutput:
        """Retrieves an analysis template within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            analysis_template_arn: The Amazon Resource Name (ARN) associated with the analysis template within a
                collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_collaboration_analysis_template(
                collaboration_identifier, analysis_template_arn, request_options=request_options
            ),
        )

    def list_analysis_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnalysisTemplatesOutput:
        """Lists analysis templates that the caller owns.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            self._with_raw_response.list_analysis_templates(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_collaboration_analysis_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationAnalysisTemplatesOutput:
        """Lists analysis templates within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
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
            self._with_raw_response.list_collaboration_analysis_templates(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        body: (
            MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
            | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAnalysisTemplateOutput:
        """Updates the analysis template metadata.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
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
            self._with_raw_response.update_analysis_template(
                membership_identifier, analysis_template_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AnalysistemplatesWithRawResponse:
        return self._with_raw_response


class AsyncAnalysistemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalysistemplatesWithRawResponse(client, server, auth)

    async def create_analysis_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAnalysisTemplateOutput:
        """Creates a new analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            await self._with_raw_response.create_analysis_template(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_analysis_template(
                membership_identifier, analysis_template_identifier, request_options=request_options
            ),
        )

    async def get_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAnalysisTemplateOutput:
        """Retrieves an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_analysis_template(
                membership_identifier, analysis_template_identifier, request_options=request_options
            ),
        )

    async def get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        analysis_template_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCollaborationAnalysisTemplateOutput:
        """Retrieves an analysis template within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            analysis_template_arn: The Amazon Resource Name (ARN) associated with the analysis template within a
                collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_collaboration_analysis_template(
                collaboration_identifier, analysis_template_arn, request_options=request_options
            ),
        )

    async def list_analysis_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnalysisTemplatesOutput:
        """Lists analysis templates that the caller owns.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            await self._with_raw_response.list_analysis_templates(
                membership_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_collaboration_analysis_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationAnalysisTemplatesOutput:
        """Lists analysis templates within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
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
            await self._with_raw_response.list_collaboration_analysis_templates(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        body: (
            MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
            | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAnalysisTemplateOutput:
        """Updates the analysis template metadata.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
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
            await self._with_raw_response.update_analysis_template(
                membership_identifier, analysis_template_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalysistemplatesWithRawResponse:
        return self._with_raw_response


class AnalysistemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_analysis_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnalysisTemplateOutput, CreateAnalysisTemplateErrorBody]:
        """Creates a new analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysistemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAnalysisTemplateOutput],
            error_mapper=create_analysis_template_error_mapper,
            request_options=request_options,
        )

    def delete_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAnalysisTemplateErrorBody]:
        """Deletes an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_analysis_template_error_mapper,
            request_options=request_options,
        )

    def get_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAnalysisTemplateOutput, GetAnalysisTemplateErrorBody]:
        """Retrieves an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnalysisTemplateOutput],
            error_mapper=get_analysis_template_error_mapper,
            request_options=request_options,
        )

    def get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        analysis_template_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationAnalysisTemplateOutput, GetCollaborationAnalysisTemplateErrorBody]:
        """Retrieves an analysis template within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            analysis_template_arn: The Amazon Resource Name (ARN) associated with the analysis template within a
                collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/analysistemplates/{analysisTemplateArn}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("analysisTemplateArn", analysis_template_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCollaborationAnalysisTemplateOutput],
            error_mapper=get_collaboration_analysis_template_error_mapper,
            request_options=request_options,
        )

    def list_analysis_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalysisTemplatesOutput, ListAnalysisTemplatesErrorBody]:
        """Lists analysis templates that the caller owns.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysistemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnalysisTemplatesOutput],
            error_mapper=list_analysis_templates_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_analysis_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationAnalysisTemplatesOutput, ListCollaborationAnalysisTemplatesErrorBody]:
        """Lists analysis templates within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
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
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/analysistemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationAnalysisTemplatesOutput],
            error_mapper=list_collaboration_analysis_templates_error_mapper,
            request_options=request_options,
        )

    def update_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        body: (
            MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
            | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnalysisTemplateOutput, UpdateAnalysisTemplateErrorBody]:
        """Updates the analysis template metadata.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
                    | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAnalysisTemplateOutput],
            error_mapper=update_analysis_template_error_mapper,
            request_options=request_options,
        )


class AsyncAnalysistemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_analysis_template(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnalysisTemplateOutput, CreateAnalysisTemplateErrorBody]:
        """Creates a new analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysistemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAnalysisTemplateOutput],
            error_mapper=create_analysis_template_error_mapper,
            request_options=request_options,
        )

    async def delete_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAnalysisTemplateErrorBody]:
        """Deletes an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_analysis_template_error_mapper,
            request_options=request_options,
        )

    async def get_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAnalysisTemplateOutput, GetAnalysisTemplateErrorBody]:
        """Retrieves an analysis template.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnalysisTemplateOutput],
            error_mapper=get_analysis_template_error_mapper,
            request_options=request_options,
        )

    async def get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        analysis_template_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCollaborationAnalysisTemplateOutput, GetCollaborationAnalysisTemplateErrorBody]:
        """Retrieves an analysis template within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            analysis_template_arn: The Amazon Resource Name (ARN) associated with the analysis template within a
                collaboration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/analysistemplates/{analysisTemplateArn}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("analysisTemplateArn", analysis_template_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCollaborationAnalysisTemplateOutput],
            error_mapper=get_collaboration_analysis_template_error_mapper,
            request_options=request_options,
        )

    async def list_analysis_templates(
        self,
        membership_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalysisTemplatesOutput, ListAnalysisTemplatesErrorBody]:
        """Lists analysis templates that the caller owns.

        Args:
            membership_identifier: The identifier for a membership resource.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysistemplates"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnalysisTemplatesOutput],
            error_mapper=list_analysis_templates_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_analysis_templates(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationAnalysisTemplatesOutput, ListCollaborationAnalysisTemplatesErrorBody]:
        """Lists analysis templates within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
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
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/analysistemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationAnalysisTemplatesOutput],
            error_mapper=list_collaboration_analysis_templates_error_mapper,
            request_options=request_options,
        )

    async def update_analysis_template(
        self,
        membership_identifier: str,
        analysis_template_identifier: str,
        *,
        body: (
            MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
            | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnalysisTemplateOutput, UpdateAnalysisTemplateErrorBody]:
        """Updates the analysis template metadata.

        Args:
            membership_identifier: The identifier for a membership resource.
            analysis_template_identifier: The identifier for the analysis template resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisTemplateIdentifier", analysis_template_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate
                    | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAnalysisTemplateOutput],
            error_mapper=update_analysis_template_error_mapper,
            request_options=request_options,
        )
