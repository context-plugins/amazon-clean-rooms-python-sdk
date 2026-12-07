from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.analysislogexports import AsyncAnalysislogexports
from .apis.analysisrule_api import AsyncAnalysisruleApi
from .apis.analysistemplates import AsyncAnalysistemplates
from .apis.changerequests import AsyncChangerequests
from .apis.collaborations import AsyncCollaborations
from .apis.configured_tables import AsyncConfiguredTables
from .apis.configuredaudiencemodelassociations import AsyncConfiguredaudiencemodelassociations
from .apis.configuredtableassociations import AsyncConfiguredtableassociations
from .apis.idmappingtables import AsyncIdmappingtables
from .apis.idnamespaceassociations import AsyncIdnamespaceassociations
from .apis.intermediatetables import AsyncIntermediatetables
from .apis.memberships import AsyncMemberships
from .apis.operations import AsyncOperations
from .apis.privacybudgettemplates import AsyncPrivacybudgettemplates
from .apis.protected_queries import AsyncProtectedQueries
from .apis.protectedjobs import AsyncProtectedjobs
from .apis.tags import AsyncTags
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCleanRoomsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonCleanRoomsClient(BaseAmazonCleanRoomsClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCleanRoomsClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CLEAN_ROOMS_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def analysislogexports(self) -> AsyncAnalysislogexports:
        return AsyncAnalysislogexports(self._raw_client, self._server, self._auth)

    @cached_property
    def analysisrule_api(self) -> AsyncAnalysisruleApi:
        return AsyncAnalysisruleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def analysistemplates(self) -> AsyncAnalysistemplates:
        return AsyncAnalysistemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def changerequests(self) -> AsyncChangerequests:
        return AsyncChangerequests(self._raw_client, self._server, self._auth)

    @cached_property
    def collaborations(self) -> AsyncCollaborations:
        return AsyncCollaborations(self._raw_client, self._server, self._auth)

    @cached_property
    def configured_tables(self) -> AsyncConfiguredTables:
        return AsyncConfiguredTables(self._raw_client, self._server, self._auth)

    @cached_property
    def configuredaudiencemodelassociations(self) -> AsyncConfiguredaudiencemodelassociations:
        return AsyncConfiguredaudiencemodelassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def configuredtableassociations(self) -> AsyncConfiguredtableassociations:
        return AsyncConfiguredtableassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def idmappingtables(self) -> AsyncIdmappingtables:
        return AsyncIdmappingtables(self._raw_client, self._server, self._auth)

    @cached_property
    def idnamespaceassociations(self) -> AsyncIdnamespaceassociations:
        return AsyncIdnamespaceassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def intermediatetables(self) -> AsyncIntermediatetables:
        return AsyncIntermediatetables(self._raw_client, self._server, self._auth)

    @cached_property
    def memberships(self) -> AsyncMemberships:
        return AsyncMemberships(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def privacybudgettemplates(self) -> AsyncPrivacybudgettemplates:
        return AsyncPrivacybudgettemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def protected_queries(self) -> AsyncProtectedQueries:
        return AsyncProtectedQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def protectedjobs(self) -> AsyncProtectedjobs:
        return AsyncProtectedjobs(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCleanRoomsClient
