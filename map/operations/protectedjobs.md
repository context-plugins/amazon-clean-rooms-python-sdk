<!-- Generated file — do not edit; regenerated with the SDK. -->

# Protectedjobs — operations

Accessor: `client.protectedjobs` · Source: `amazon_clean_rooms/apis/protectedjobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.protectedjobs.get_protected_job

- **Route**: `GET /memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_protected_job(membership_identifier: str, protected_job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `protected_job_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `protected_job_identifier` — path `protectedJobIdentifier`
- **Returns (parsed)**: `GetProtectedJobOutput`
- **Returns (raw)**: `ApiResult[GetProtectedJobOutput, GetProtectedJobErrorBody]`
- **Error**: `GetProtectedJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProtectedJobOutput` | `amazon_clean_rooms/models/get_protected_job_output.py` |
| `GetProtectedJobErrorBody` | `amazon_clean_rooms/errors/get_protected_job_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protectedjobs.list_protected_jobs

- **Route**: `GET /memberships/{membershipIdentifier}/protectedJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_protected_jobs(membership_identifier: str, *, status: StatusListProtectedJobsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListProtectedJobsOutput`
- **Returns (raw)**: `ApiResult[ListProtectedJobsOutput, ListProtectedJobsErrorBody]`
- **Error**: `ListProtectedJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListProtectedJobsOrStr` | `amazon_clean_rooms/models/enums/status_list_protected_jobs.py` |
| `ListProtectedJobsOutput` | `amazon_clean_rooms/models/list_protected_jobs_output.py` |
| `ListProtectedJobsErrorBody` | `amazon_clean_rooms/errors/list_protected_jobs_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protectedjobs.start_protected_job

- **Route**: `POST /memberships/{membershipIdentifier}/protectedJobs`
- **Auth**: `sigv4`
- **Signature**: `def start_protected_job(membership_identifier: str, *, body: MembershipsProtectedJobsRequestStartProtectedJob | MembershipsProtectedJobsRequestStartProtectedJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartProtectedJobOutput`
- **Returns (raw)**: `ApiResult[StartProtectedJobOutput, StartProtectedJobErrorBody]`
- **Error**: `StartProtectedJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsProtectedJobsRequestStartProtectedJob` | `amazon_clean_rooms/models/memberships_protected_jobs_request_start_protected_job.py` |
| `MembershipsProtectedJobsRequestStartProtectedJobDict` | `amazon_clean_rooms/models/memberships_protected_jobs_request_start_protected_job.py` |
| `StartProtectedJobOutput` | `amazon_clean_rooms/models/start_protected_job_output.py` |
| `StartProtectedJobErrorBody` | `amazon_clean_rooms/errors/start_protected_job_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protectedjobs.update_protected_job

- **Route**: `PATCH /memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_protected_job(membership_identifier: str, protected_job_identifier: str, *, body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `protected_job_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `protected_job_identifier` — path `protectedJobIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateProtectedJobOutput`
- **Returns (raw)**: `ApiResult[UpdateProtectedJobOutput, UpdateProtectedJobErrorBody]`
- **Error**: `UpdateProtectedJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsProtectedJobsRequest` | `amazon_clean_rooms/models/memberships_protected_jobs_request.py` |
| `MembershipsProtectedJobsRequestDict` | `amazon_clean_rooms/models/memberships_protected_jobs_request.py` |
| `UpdateProtectedJobOutput` | `amazon_clean_rooms/models/update_protected_job_output.py` |
| `UpdateProtectedJobErrorBody` | `amazon_clean_rooms/errors/update_protected_job_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

