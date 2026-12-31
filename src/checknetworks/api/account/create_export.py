from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_export_body import CreateExportBody
from ...models.create_export_response_202 import CreateExportResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/exports",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateExportResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreateExportResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateExportResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateExportResponse202 | Error]:
    """ Start an Export

     >**Required Scope(s):** the read scope of the type: `voice:read` for `cdrs`, `sms:read` for `sms`,
    `billing:read` for `invoiceLines`, `data:read` for `dataUsage`

    Writes a large export in the background instead of one long streamed
    response. The call answers `202` with the export at once. Follow it with
    `GET /exports/{exportId}`, or wait for `export.ready` or `export.failed`.
    A ready export carries a signed `downloadUrl`, good for an hour. We keep
    its file for 91 days.

    The rows are the streamed reads' own. A file holds what `?format=` on
    the list would have streamed for the same window and filters:

    - `cdrs`: `GET /voice/cdrs`. Filters `trunk`, `endUser`, `direction`,
      `disposition`, `q`, `invoice`, `sort`. A `csv` file leaves out the
      call quality fields, as the streamed CSV does; `ndjson` keeps them.
    - `sms`: `GET /sms`. Filters `direction`, `status`, `q`, `sort`.
    - `invoiceLines`: each invoice issued in the window, one row per line as
      `GET /account/invoices/{invoiceId}?format=csv` has it. No filters.
    - `dataUsage`: one row per data service per day, as
      `GET /data/services/{ref}/usage` buckets it (`serviceId`, `date`,
      `downloadBytes`, `uploadBytes`, `totalBytes`). Filter `serviceId`.
      Each day is a day on your account's time zone, the zone your bills
      are cut in. The export runs in the background, so `CN-Time-Zone`
      sets how `from` and `to` are read, not the days.

    `from` is required and `to` defaults to now. The window is at most 93
    days. A filter the type does not take, or a value the list would refuse,
    answers `422`. At most 3 exports run at once on an account. A fourth,
    while 3 are queued or running, answers `409`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExportResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateExportResponse202 | Error | None:
    """ Start an Export

     >**Required Scope(s):** the read scope of the type: `voice:read` for `cdrs`, `sms:read` for `sms`,
    `billing:read` for `invoiceLines`, `data:read` for `dataUsage`

    Writes a large export in the background instead of one long streamed
    response. The call answers `202` with the export at once. Follow it with
    `GET /exports/{exportId}`, or wait for `export.ready` or `export.failed`.
    A ready export carries a signed `downloadUrl`, good for an hour. We keep
    its file for 91 days.

    The rows are the streamed reads' own. A file holds what `?format=` on
    the list would have streamed for the same window and filters:

    - `cdrs`: `GET /voice/cdrs`. Filters `trunk`, `endUser`, `direction`,
      `disposition`, `q`, `invoice`, `sort`. A `csv` file leaves out the
      call quality fields, as the streamed CSV does; `ndjson` keeps them.
    - `sms`: `GET /sms`. Filters `direction`, `status`, `q`, `sort`.
    - `invoiceLines`: each invoice issued in the window, one row per line as
      `GET /account/invoices/{invoiceId}?format=csv` has it. No filters.
    - `dataUsage`: one row per data service per day, as
      `GET /data/services/{ref}/usage` buckets it (`serviceId`, `date`,
      `downloadBytes`, `uploadBytes`, `totalBytes`). Filter `serviceId`.
      Each day is a day on your account's time zone, the zone your bills
      are cut in. The export runs in the background, so `CN-Time-Zone`
      sets how `from` and `to` are read, not the days.

    `from` is required and `to` defaults to now. The window is at most 93
    days. A filter the type does not take, or a value the list would refuse,
    answers `422`. At most 3 exports run at once on an account. A fourth,
    while 3 are queued or running, answers `409`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExportResponse202 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateExportResponse202 | Error]:
    """ Start an Export

     >**Required Scope(s):** the read scope of the type: `voice:read` for `cdrs`, `sms:read` for `sms`,
    `billing:read` for `invoiceLines`, `data:read` for `dataUsage`

    Writes a large export in the background instead of one long streamed
    response. The call answers `202` with the export at once. Follow it with
    `GET /exports/{exportId}`, or wait for `export.ready` or `export.failed`.
    A ready export carries a signed `downloadUrl`, good for an hour. We keep
    its file for 91 days.

    The rows are the streamed reads' own. A file holds what `?format=` on
    the list would have streamed for the same window and filters:

    - `cdrs`: `GET /voice/cdrs`. Filters `trunk`, `endUser`, `direction`,
      `disposition`, `q`, `invoice`, `sort`. A `csv` file leaves out the
      call quality fields, as the streamed CSV does; `ndjson` keeps them.
    - `sms`: `GET /sms`. Filters `direction`, `status`, `q`, `sort`.
    - `invoiceLines`: each invoice issued in the window, one row per line as
      `GET /account/invoices/{invoiceId}?format=csv` has it. No filters.
    - `dataUsage`: one row per data service per day, as
      `GET /data/services/{ref}/usage` buckets it (`serviceId`, `date`,
      `downloadBytes`, `uploadBytes`, `totalBytes`). Filter `serviceId`.
      Each day is a day on your account's time zone, the zone your bills
      are cut in. The export runs in the background, so `CN-Time-Zone`
      sets how `from` and `to` are read, not the days.

    `from` is required and `to` defaults to now. The window is at most 93
    days. A filter the type does not take, or a value the list would refuse,
    answers `422`. At most 3 exports run at once on an account. A fourth,
    while 3 are queued or running, answers `409`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExportResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateExportBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateExportResponse202 | Error | None:
    """ Start an Export

     >**Required Scope(s):** the read scope of the type: `voice:read` for `cdrs`, `sms:read` for `sms`,
    `billing:read` for `invoiceLines`, `data:read` for `dataUsage`

    Writes a large export in the background instead of one long streamed
    response. The call answers `202` with the export at once. Follow it with
    `GET /exports/{exportId}`, or wait for `export.ready` or `export.failed`.
    A ready export carries a signed `downloadUrl`, good for an hour. We keep
    its file for 91 days.

    The rows are the streamed reads' own. A file holds what `?format=` on
    the list would have streamed for the same window and filters:

    - `cdrs`: `GET /voice/cdrs`. Filters `trunk`, `endUser`, `direction`,
      `disposition`, `q`, `invoice`, `sort`. A `csv` file leaves out the
      call quality fields, as the streamed CSV does; `ndjson` keeps them.
    - `sms`: `GET /sms`. Filters `direction`, `status`, `q`, `sort`.
    - `invoiceLines`: each invoice issued in the window, one row per line as
      `GET /account/invoices/{invoiceId}?format=csv` has it. No filters.
    - `dataUsage`: one row per data service per day, as
      `GET /data/services/{ref}/usage` buckets it (`serviceId`, `date`,
      `downloadBytes`, `uploadBytes`, `totalBytes`). Filter `serviceId`.
      Each day is a day on your account's time zone, the zone your bills
      are cut in. The export runs in the background, so `CN-Time-Zone`
      sets how `from` and `to` are read, not the days.

    `from` is required and `to` defaults to now. The window is at most 93
    days. A filter the type does not take, or a value the list would refuse,
    answers `422`. At most 3 exports run at once on an account. A fourth,
    while 3 are queued or running, answers `409`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExportResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
