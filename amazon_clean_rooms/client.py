from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.analysislogexports import Analysislogexports
from .apis.analysisrule_api import AnalysisruleApi
from .apis.analysistemplates import Analysistemplates
from .apis.changerequests import Changerequests
from .apis.collaborations import Collaborations
from .apis.configured_tables import ConfiguredTables
from .apis.configuredaudiencemodelassociations import Configuredaudiencemodelassociations
from .apis.configuredtableassociations import Configuredtableassociations
from .apis.idmappingtables import Idmappingtables
from .apis.idnamespaceassociations import Idnamespaceassociations
from .apis.intermediatetables import Intermediatetables
from .apis.memberships import Memberships
from .apis.operations import Operations
from .apis.privacybudgettemplates import Privacybudgettemplates
from .apis.protected_queries import ProtectedQueries
from .apis.protectedjobs import Protectedjobs
from .apis.tags import Tags
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCleanRoomsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonCleanRoomsClient(BaseAmazonCleanRoomsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def analysislogexports(self) -> Analysislogexports:
        return Analysislogexports(self._raw_client, self._server, self._auth)

    @cached_property
    def analysisrule_api(self) -> AnalysisruleApi:
        return AnalysisruleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def analysistemplates(self) -> Analysistemplates:
        return Analysistemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def changerequests(self) -> Changerequests:
        return Changerequests(self._raw_client, self._server, self._auth)

    @cached_property
    def collaborations(self) -> Collaborations:
        return Collaborations(self._raw_client, self._server, self._auth)

    @cached_property
    def configured_tables(self) -> ConfiguredTables:
        return ConfiguredTables(self._raw_client, self._server, self._auth)

    @cached_property
    def configuredaudiencemodelassociations(self) -> Configuredaudiencemodelassociations:
        return Configuredaudiencemodelassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def configuredtableassociations(self) -> Configuredtableassociations:
        return Configuredtableassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def idmappingtables(self) -> Idmappingtables:
        return Idmappingtables(self._raw_client, self._server, self._auth)

    @cached_property
    def idnamespaceassociations(self) -> Idnamespaceassociations:
        return Idnamespaceassociations(self._raw_client, self._server, self._auth)

    @cached_property
    def intermediatetables(self) -> Intermediatetables:
        return Intermediatetables(self._raw_client, self._server, self._auth)

    @cached_property
    def memberships(self) -> Memberships:
        return Memberships(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def privacybudgettemplates(self) -> Privacybudgettemplates:
        return Privacybudgettemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def protected_queries(self) -> ProtectedQueries:
        return ProtectedQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def protectedjobs(self) -> Protectedjobs:
        return Protectedjobs(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonCleanRoomsClient
