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
from ..errors.get_protected_job_error import GetProtectedJobErrorBody, get_protected_job_error_mapper
from ..errors.list_protected_jobs_error import ListProtectedJobsErrorBody, list_protected_jobs_error_mapper
from ..errors.start_protected_job_error import StartProtectedJobErrorBody, start_protected_job_error_mapper
from ..errors.update_protected_job_error import UpdateProtectedJobErrorBody, update_protected_job_error_mapper
from ..models.enums.status_list_protected_jobs import StatusListProtectedJobsOrStr
from ..models.get_protected_job_output import GetProtectedJobOutput
from ..models.list_protected_jobs_output import ListProtectedJobsOutput
from ..models.memberships_protected_jobs_request import (
    MembershipsProtectedJobsRequest,
    MembershipsProtectedJobsRequestDict,
)
from ..models.memberships_protected_jobs_request_start_protected_job import (
    MembershipsProtectedJobsRequestStartProtectedJob,
    MembershipsProtectedJobsRequestStartProtectedJobDict,
)
from ..models.start_protected_job_output import StartProtectedJobOutput
from ..models.update_protected_job_output import UpdateProtectedJobOutput
from ..server.server import Server


class Protectedjobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProtectedjobsWithRawResponse(client, server, auth)

    def get_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetProtectedJobOutput:
        """Returns job processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected job instance.
            protected_job_identifier: The identifier for the protected job instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_protected_job(
                membership_identifier, protected_job_identifier, request_options=request_options
            ),
        )

    def list_protected_jobs(
        self,
        membership_identifier: str,
        *,
        status: StatusListProtectedJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProtectedJobsOutput:
        """Lists protected jobs, sorted by most recent job.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected job.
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
            self._with_raw_response.list_protected_jobs(
                membership_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_protected_job(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedJobsRequestStartProtectedJob
            | MembershipsProtectedJobsRequestStartProtectedJobDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartProtectedJobOutput:
        """Creates a protected job that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this job against. Currently accepts a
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
            self._with_raw_response.start_protected_job(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def update_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProtectedJobOutput:
        """Updates the processing of a currently running job.

        Args:
            membership_identifier: The identifier for a member of a protected job instance.
            protected_job_identifier: The identifier of the protected job to update.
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
            self._with_raw_response.update_protected_job(
                membership_identifier, protected_job_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProtectedjobsWithRawResponse:
        return self._with_raw_response


class AsyncProtectedjobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProtectedjobsWithRawResponse(client, server, auth)

    async def get_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProtectedJobOutput:
        """Returns job processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected job instance.
            protected_job_identifier: The identifier for the protected job instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_protected_job(
                membership_identifier, protected_job_identifier, request_options=request_options
            ),
        )

    async def list_protected_jobs(
        self,
        membership_identifier: str,
        *,
        status: StatusListProtectedJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProtectedJobsOutput:
        """Lists protected jobs, sorted by most recent job.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected job.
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
            await self._with_raw_response.list_protected_jobs(
                membership_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_protected_job(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedJobsRequestStartProtectedJob
            | MembershipsProtectedJobsRequestStartProtectedJobDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartProtectedJobOutput:
        """Creates a protected job that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this job against. Currently accepts a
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
            await self._with_raw_response.start_protected_job(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def update_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProtectedJobOutput:
        """Updates the processing of a currently running job.

        Args:
            membership_identifier: The identifier for a member of a protected job instance.
            protected_job_identifier: The identifier of the protected job to update.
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
            await self._with_raw_response.update_protected_job(
                membership_identifier, protected_job_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProtectedjobsWithRawResponse:
        return self._with_raw_response


class ProtectedjobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProtectedJobOutput, GetProtectedJobErrorBody]:
        """Returns job processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected job instance.
            protected_job_identifier: The identifier for the protected job instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedJobIdentifier", protected_job_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProtectedJobOutput],
            error_mapper=get_protected_job_error_mapper,
            request_options=request_options,
        )

    def list_protected_jobs(
        self,
        membership_identifier: str,
        *,
        status: StatusListProtectedJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProtectedJobsOutput, ListProtectedJobsErrorBody]:
        """Lists protected jobs, sorted by most recent job.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected job.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedJobs"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[StatusListProtectedJobsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProtectedJobsOutput],
            error_mapper=list_protected_jobs_error_mapper,
            request_options=request_options,
        )

    def start_protected_job(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedJobsRequestStartProtectedJob
            | MembershipsProtectedJobsRequestStartProtectedJobDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProtectedJobOutput, StartProtectedJobErrorBody]:
        """Creates a protected job that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this job against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedJobs"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsProtectedJobsRequestStartProtectedJob
                    | MembershipsProtectedJobsRequestStartProtectedJobDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartProtectedJobOutput],
            error_mapper=start_protected_job_error_mapper,
            request_options=request_options,
        )

    def update_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProtectedJobOutput, UpdateProtectedJobErrorBody]:
        """Updates the processing of a currently running job.

        Args:
            membership_identifier: The identifier for a member of a protected job instance.
            protected_job_identifier: The identifier of the protected job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedJobIdentifier", protected_job_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProtectedJobOutput],
            error_mapper=update_protected_job_error_mapper,
            request_options=request_options,
        )


class AsyncProtectedjobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProtectedJobOutput, GetProtectedJobErrorBody]:
        """Returns job processing metadata.

        Args:
            membership_identifier: The identifier for a membership in a protected job instance.
            protected_job_identifier: The identifier for the protected job instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedJobIdentifier", protected_job_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProtectedJobOutput],
            error_mapper=get_protected_job_error_mapper,
            request_options=request_options,
        )

    async def list_protected_jobs(
        self,
        membership_identifier: str,
        *,
        status: StatusListProtectedJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProtectedJobsOutput, ListProtectedJobsErrorBody]:
        """Lists protected jobs, sorted by most recent job.

        Args:
            membership_identifier: The identifier for the membership in the collaboration.
            status: A filter on the status of the protected job.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedJobs"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[StatusListProtectedJobsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProtectedJobsOutput],
            error_mapper=list_protected_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_protected_job(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsProtectedJobsRequestStartProtectedJob
            | MembershipsProtectedJobsRequestStartProtectedJobDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartProtectedJobOutput, StartProtectedJobErrorBody]:
        """Creates a protected job that is started by Clean Rooms.

        Args:
            membership_identifier: A unique identifier for the membership to run this job against. Currently accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/protectedJobs"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsProtectedJobsRequestStartProtectedJob
                    | MembershipsProtectedJobsRequestStartProtectedJobDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartProtectedJobOutput],
            error_mapper=start_protected_job_error_mapper,
            request_options=request_options,
        )

    async def update_protected_job(
        self,
        membership_identifier: str,
        protected_job_identifier: str,
        *,
        body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProtectedJobOutput, UpdateProtectedJobErrorBody]:
        """Updates the processing of a currently running job.

        Args:
            membership_identifier: The identifier for a member of a protected job instance.
            protected_job_identifier: The identifier of the protected job to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("protectedJobIdentifier", protected_job_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProtectedJobOutput],
            error_mapper=update_protected_job_error_mapper,
            request_options=request_options,
        )
