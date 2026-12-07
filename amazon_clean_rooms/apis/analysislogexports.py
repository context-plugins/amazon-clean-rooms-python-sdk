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
from ..errors.get_analysis_log_export_error import GetAnalysisLogExportErrorBody, get_analysis_log_export_error_mapper
from ..errors.list_analysis_log_exports_error import (
    ListAnalysisLogExportsErrorBody,
    list_analysis_log_exports_error_mapper,
)
from ..errors.start_analysis_log_export_error import (
    StartAnalysisLogExportErrorBody,
    start_analysis_log_export_error_mapper,
)
from ..models.enums.status_list_analysis_log_exports import StatusListAnalysisLogExportsOrStr
from ..models.get_analysis_log_export_output import GetAnalysisLogExportOutput
from ..models.list_analysis_log_exports_output import ListAnalysisLogExportsOutput
from ..models.memberships_analysislogexports_request import (
    MembershipsAnalysislogexportsRequest,
    MembershipsAnalysislogexportsRequestDict,
)
from ..models.start_analysis_log_export_output import StartAnalysisLogExportOutput
from ..server.server import Server


class Analysislogexports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalysislogexportsWithRawResponse(client, server, auth)

    def get_analysis_log_export(
        self,
        membership_identifier: str,
        analysis_log_export_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAnalysisLogExportOutput:
        """Returns information about an analysis log export, including its current status and, if the export failed, the
        reason for the failure. Poll this operation until the status is SUCCESS or FAILED. An export can't be canceled
        after it starts.

        Args:
            membership_identifier: A unique identifier for the membership that the analysis log export belongs to.
                Currently accepts the membership ID.
            analysis_log_export_identifier: The unique identifier of the analysis log export to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_analysis_log_export(
                membership_identifier, analysis_log_export_identifier, request_options=request_options
            ),
        )

    def list_analysis_log_exports(
        self,
        membership_identifier: str,
        *,
        analysis_identifier: str | None = None,
        status: StatusListAnalysisLogExportsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnalysisLogExportsOutput:
        """Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the nextToken
        parameter to retrieve additional results.

        Args:
            membership_identifier: A unique identifier for the membership to list analysis log exports for. Currently
                accepts the membership ID.
            analysis_identifier: A filter on the unique identifier of the protected query that the analysis logs were
                exported for.
            status: A filter on the status of the analysis log export.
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
            self._with_raw_response.list_analysis_log_exports(
                membership_identifier,
                analysis_identifier=analysis_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_analysis_log_export(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAnalysisLogExportOutput:
        """Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the
        exported logs to diagnose a query that failed or that ran more slowly than you expected. Clean Rooms exports a
        redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your
        choice, such as Spark History Server. For details about what the exported logs contain, see
        https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html. The export runs
        asynchronously and returns with a status of IN_PROGRESS. Call GetAnalysisLogExport to poll for the final status.
        To use this operation, you must have the CAN_EXPORT_QUERY_ANALYSIS_LOG ability for your membership. You must
        also be the query runner or the query payer. Having the ability alone is not sufficient. The query must have
        reached a terminal state, and it must have reached the execution stage. A query that failed validation or that
        was canceled before it started produces no Spark logs. Log export isn't supported for queries that use
        differential privacy, and isn't supported for PySpark jobs. The destination bucket must be in the same Amazon
        Web Services Reg

        Args:
            membership_identifier: A unique identifier for the membership to export the analysis logs for. Currently
                accepts a membership ID.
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
            self._with_raw_response.start_analysis_log_export(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AnalysislogexportsWithRawResponse:
        return self._with_raw_response


class AsyncAnalysislogexports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalysislogexportsWithRawResponse(client, server, auth)

    async def get_analysis_log_export(
        self,
        membership_identifier: str,
        analysis_log_export_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAnalysisLogExportOutput:
        """Returns information about an analysis log export, including its current status and, if the export failed, the
        reason for the failure. Poll this operation until the status is SUCCESS or FAILED. An export can't be canceled
        after it starts.

        Args:
            membership_identifier: A unique identifier for the membership that the analysis log export belongs to.
                Currently accepts the membership ID.
            analysis_log_export_identifier: The unique identifier of the analysis log export to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_analysis_log_export(
                membership_identifier, analysis_log_export_identifier, request_options=request_options
            ),
        )

    async def list_analysis_log_exports(
        self,
        membership_identifier: str,
        *,
        analysis_identifier: str | None = None,
        status: StatusListAnalysisLogExportsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnalysisLogExportsOutput:
        """Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the nextToken
        parameter to retrieve additional results.

        Args:
            membership_identifier: A unique identifier for the membership to list analysis log exports for. Currently
                accepts the membership ID.
            analysis_identifier: A filter on the unique identifier of the protected query that the analysis logs were
                exported for.
            status: A filter on the status of the analysis log export.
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
            await self._with_raw_response.list_analysis_log_exports(
                membership_identifier,
                analysis_identifier=analysis_identifier,
                status=status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_analysis_log_export(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAnalysisLogExportOutput:
        """Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the
        exported logs to diagnose a query that failed or that ran more slowly than you expected. Clean Rooms exports a
        redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your
        choice, such as Spark History Server. For details about what the exported logs contain, see
        https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html. The export runs
        asynchronously and returns with a status of IN_PROGRESS. Call GetAnalysisLogExport to poll for the final status.
        To use this operation, you must have the CAN_EXPORT_QUERY_ANALYSIS_LOG ability for your membership. You must
        also be the query runner or the query payer. Having the ability alone is not sufficient. The query must have
        reached a terminal state, and it must have reached the execution stage. A query that failed validation or that
        was canceled before it started produces no Spark logs. Log export isn't supported for queries that use
        differential privacy, and isn't supported for PySpark jobs. The destination bucket must be in the same Amazon
        Web Services Reg

        Args:
            membership_identifier: A unique identifier for the membership to export the analysis logs for. Currently
                accepts a membership ID.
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
            await self._with_raw_response.start_analysis_log_export(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalysislogexportsWithRawResponse:
        return self._with_raw_response


class AnalysislogexportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_analysis_log_export(
        self,
        membership_identifier: str,
        analysis_log_export_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAnalysisLogExportOutput, GetAnalysisLogExportErrorBody]:
        """Returns information about an analysis log export, including its current status and, if the export failed, the
        reason for the failure. Poll this operation until the status is SUCCESS or FAILED. An export can't be canceled
        after it starts.

        Args:
            membership_identifier: A unique identifier for the membership that the analysis log export belongs to.
                Currently accepts the membership ID.
            analysis_log_export_identifier: The unique identifier of the analysis log export to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysislogexports/{analysisLogExportIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisLogExportIdentifier", analysis_log_export_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnalysisLogExportOutput],
            error_mapper=get_analysis_log_export_error_mapper,
            request_options=request_options,
        )

    def list_analysis_log_exports(
        self,
        membership_identifier: str,
        *,
        analysis_identifier: str | None = None,
        status: StatusListAnalysisLogExportsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalysisLogExportsOutput, ListAnalysisLogExportsErrorBody]:
        """Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the nextToken
        parameter to retrieve additional results.

        Args:
            membership_identifier: A unique identifier for the membership to list analysis log exports for. Currently
                accepts the membership ID.
            analysis_identifier: A filter on the unique identifier of the protected query that the analysis logs were
                exported for.
            status: A filter on the status of the analysis log export.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysislogexports"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[str | None]("analysisIdentifier", analysis_identifier),
                param[StatusListAnalysisLogExportsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnalysisLogExportsOutput],
            error_mapper=list_analysis_log_exports_error_mapper,
            request_options=request_options,
        )

    def start_analysis_log_export(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAnalysisLogExportOutput, StartAnalysisLogExportErrorBody]:
        """Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the
        exported logs to diagnose a query that failed or that ran more slowly than you expected. Clean Rooms exports a
        redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your
        choice, such as Spark History Server. For details about what the exported logs contain, see
        https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html. The export runs
        asynchronously and returns with a status of IN_PROGRESS. Call GetAnalysisLogExport to poll for the final status.
        To use this operation, you must have the CAN_EXPORT_QUERY_ANALYSIS_LOG ability for your membership. You must
        also be the query runner or the query payer. Having the ability alone is not sufficient. The query must have
        reached a terminal state, and it must have reached the execution stage. A query that failed validation or that
        was canceled before it started produces no Spark logs. Log export isn't supported for queries that use
        differential privacy, and isn't supported for PySpark jobs. The destination bucket must be in the same Amazon
        Web Services Reg

        Args:
            membership_identifier: A unique identifier for the membership to export the analysis logs for. Currently
                accepts a membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysislogexports"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAnalysisLogExportOutput],
            error_mapper=start_analysis_log_export_error_mapper,
            request_options=request_options,
        )


class AsyncAnalysislogexportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_analysis_log_export(
        self,
        membership_identifier: str,
        analysis_log_export_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAnalysisLogExportOutput, GetAnalysisLogExportErrorBody]:
        """Returns information about an analysis log export, including its current status and, if the export failed, the
        reason for the failure. Poll this operation until the status is SUCCESS or FAILED. An export can't be canceled
        after it starts.

        Args:
            membership_identifier: A unique identifier for the membership that the analysis log export belongs to.
                Currently accepts the membership ID.
            analysis_log_export_identifier: The unique identifier of the analysis log export to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/analysislogexports/{analysisLogExportIdentifier}"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("analysisLogExportIdentifier", analysis_log_export_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnalysisLogExportOutput],
            error_mapper=get_analysis_log_export_error_mapper,
            request_options=request_options,
        )

    async def list_analysis_log_exports(
        self,
        membership_identifier: str,
        *,
        analysis_identifier: str | None = None,
        status: StatusListAnalysisLogExportsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalysisLogExportsOutput, ListAnalysisLogExportsErrorBody]:
        """Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the nextToken
        parameter to retrieve additional results.

        Args:
            membership_identifier: A unique identifier for the membership to list analysis log exports for. Currently
                accepts the membership ID.
            analysis_identifier: A filter on the unique identifier of the protected query that the analysis logs were
                exported for.
            status: A filter on the status of the analysis log export.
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
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysislogexports"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[str | None]("analysisIdentifier", analysis_identifier),
                param[StatusListAnalysisLogExportsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnalysisLogExportsOutput],
            error_mapper=list_analysis_log_exports_error_mapper,
            request_options=request_options,
        )

    async def start_analysis_log_export(
        self,
        membership_identifier: str,
        *,
        body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAnalysisLogExportOutput, StartAnalysisLogExportErrorBody]:
        """Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the
        exported logs to diagnose a query that failed or that ran more slowly than you expected. Clean Rooms exports a
        redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your
        choice, such as Spark History Server. For details about what the exported logs contain, see
        https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html. The export runs
        asynchronously and returns with a status of IN_PROGRESS. Call GetAnalysisLogExport to poll for the final status.
        To use this operation, you must have the CAN_EXPORT_QUERY_ANALYSIS_LOG ability for your membership. You must
        also be the query runner or the query payer. Having the ability alone is not sufficient. The query must have
        reached a terminal state, and it must have reached the execution stage. A query that failed validation or that
        was canceled before it started produces no Spark logs. Log export isn't supported for queries that use
        differential privacy, and isn't supported for PySpark jobs. The destination bucket must be in the same Amazon
        Web Services Reg

        Args:
            membership_identifier: A unique identifier for the membership to export the analysis logs for. Currently
                accepts a membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/analysislogexports"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAnalysisLogExportOutput],
            error_mapper=start_analysis_log_export_error_mapper,
            request_options=request_options,
        )
