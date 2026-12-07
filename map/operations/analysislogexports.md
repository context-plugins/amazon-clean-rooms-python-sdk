<!-- Generated file — do not edit; regenerated with the SDK. -->

# Analysislogexports — operations

Accessor: `client.analysislogexports` · Source: `amazon_clean_rooms/apis/analysislogexports.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analysislogexports.get_analysis_log_export

- **Route**: `GET /memberships/{membershipIdentifier}/analysislogexports/{analysisLogExportIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_analysis_log_export(membership_identifier: str, analysis_log_export_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `analysis_log_export_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `analysis_log_export_identifier` — path `analysisLogExportIdentifier`
- **Returns (parsed)**: `GetAnalysisLogExportOutput`
- **Returns (raw)**: `ApiResult[GetAnalysisLogExportOutput, GetAnalysisLogExportErrorBody]`
- **Error**: `GetAnalysisLogExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnalysisLogExportOutput` | `amazon_clean_rooms/models/get_analysis_log_export_output.py` |
| `GetAnalysisLogExportErrorBody` | `amazon_clean_rooms/errors/get_analysis_log_export_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysislogexports.list_analysis_log_exports

- **Route**: `GET /memberships/{membershipIdentifier}/analysislogexports`
- **Auth**: `sigv4`
- **Signature**: `def list_analysis_log_exports(membership_identifier: str, *, analysis_identifier: str | None = None, status: StatusListAnalysisLogExportsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `analysis_identifier` — query `analysisIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAnalysisLogExportsOutput`
- **Returns (raw)**: `ApiResult[ListAnalysisLogExportsOutput, ListAnalysisLogExportsErrorBody]`
- **Error**: `ListAnalysisLogExportsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListAnalysisLogExportsOrStr` | `amazon_clean_rooms/models/enums/status_list_analysis_log_exports.py` |
| `ListAnalysisLogExportsOutput` | `amazon_clean_rooms/models/list_analysis_log_exports_output.py` |
| `ListAnalysisLogExportsErrorBody` | `amazon_clean_rooms/errors/list_analysis_log_exports_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysislogexports.start_analysis_log_export

- **Route**: `POST /memberships/{membershipIdentifier}/analysislogexports`
- **Auth**: `sigv4`
- **Signature**: `def start_analysis_log_export(membership_identifier: str, *, body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartAnalysisLogExportOutput`
- **Returns (raw)**: `ApiResult[StartAnalysisLogExportOutput, StartAnalysisLogExportErrorBody]`
- **Error**: `StartAnalysisLogExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsAnalysislogexportsRequest` | `amazon_clean_rooms/models/memberships_analysislogexports_request.py` |
| `MembershipsAnalysislogexportsRequestDict` | `amazon_clean_rooms/models/memberships_analysislogexports_request.py` |
| `StartAnalysisLogExportOutput` | `amazon_clean_rooms/models/start_analysis_log_export_output.py` |
| `StartAnalysisLogExportErrorBody` | `amazon_clean_rooms/errors/start_analysis_log_export_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

