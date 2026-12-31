from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bulk_numbers_body import BulkNumbersBody
from ...models.bulk_numbers_response_202 import BulkNumbersResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: BulkNumbersBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/numbers/bulk",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BulkNumbersResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = BulkNumbersResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BulkNumbersResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkNumbersBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[BulkNumbersResponse202 | Error]:
    """ Change Many Numbers

     >**Required Scope(s):** voice:update, and voice:delete for `release`

    Releases, routes or re-addresses up to 100 numbers in one call. Each number
    goes through the same checks as the single call and gets its own result.
    One refused number never stops the rest.

    - `release` works as `DELETE /numbers/{number}`, which says what a release
      does. Billing stops, except for a 13, 1300 or 1800 number we keep for
      the holder of its enhanced rights of use. The number cools off for 6 months for an
      Australian number and 3 months for a New Zealand number before anyone
      can order it. The API has no undo. We skip a number Check Networks has
      suspended, one porting out to another provider, one a trunk presents as
      its default caller ID, one whose release is already asked for, and one
      whose end user has a financial hardship case open. Release that one on
      its own, with `endUserRequested`. Its result gives the reason. Each release
      then runs shortly after, as a single one does.
    - `route` sends every number straight to `trunk`, a `sipUsername`. Each
      number gets its own routing, so the rest of its block is untouched. This
      replaces any failover, time-of-day or geographic routing the number had.
    - `emergencyAddress` lists every number at `emergencyAddressId`. A spare
      number takes it at once. For a number in use, we change its IPND record
      shortly after, as with `PATCH /numbers/{number}`.

    We skip a number that is not yours. `Idempotency-Key` is required. Without
    one the call answers `400`. A retry with the same key returns the first
    call's job instead of releasing or routing again.

    The call does the work before it answers. It answers `202` with the job,
    `done`, and every number's result. Read it again with
    `GET /numbers/bulk/{jobId}`. We save the job as each number is done. A
    call that stops part way leaves a job that reads `running`, with the
    results of the numbers it reached.

    Args:
        idempotency_key (str | Unset):
        body (BulkNumbersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkNumbersResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: BulkNumbersBody,
    idempotency_key: str | Unset = UNSET,

) -> BulkNumbersResponse202 | Error | None:
    """ Change Many Numbers

     >**Required Scope(s):** voice:update, and voice:delete for `release`

    Releases, routes or re-addresses up to 100 numbers in one call. Each number
    goes through the same checks as the single call and gets its own result.
    One refused number never stops the rest.

    - `release` works as `DELETE /numbers/{number}`, which says what a release
      does. Billing stops, except for a 13, 1300 or 1800 number we keep for
      the holder of its enhanced rights of use. The number cools off for 6 months for an
      Australian number and 3 months for a New Zealand number before anyone
      can order it. The API has no undo. We skip a number Check Networks has
      suspended, one porting out to another provider, one a trunk presents as
      its default caller ID, one whose release is already asked for, and one
      whose end user has a financial hardship case open. Release that one on
      its own, with `endUserRequested`. Its result gives the reason. Each release
      then runs shortly after, as a single one does.
    - `route` sends every number straight to `trunk`, a `sipUsername`. Each
      number gets its own routing, so the rest of its block is untouched. This
      replaces any failover, time-of-day or geographic routing the number had.
    - `emergencyAddress` lists every number at `emergencyAddressId`. A spare
      number takes it at once. For a number in use, we change its IPND record
      shortly after, as with `PATCH /numbers/{number}`.

    We skip a number that is not yours. `Idempotency-Key` is required. Without
    one the call answers `400`. A retry with the same key returns the first
    call's job instead of releasing or routing again.

    The call does the work before it answers. It answers `202` with the job,
    `done`, and every number's result. Read it again with
    `GET /numbers/bulk/{jobId}`. We save the job as each number is done. A
    call that stops part way leaves a job that reads `running`, with the
    results of the numbers it reached.

    Args:
        idempotency_key (str | Unset):
        body (BulkNumbersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkNumbersResponse202 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkNumbersBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[BulkNumbersResponse202 | Error]:
    """ Change Many Numbers

     >**Required Scope(s):** voice:update, and voice:delete for `release`

    Releases, routes or re-addresses up to 100 numbers in one call. Each number
    goes through the same checks as the single call and gets its own result.
    One refused number never stops the rest.

    - `release` works as `DELETE /numbers/{number}`, which says what a release
      does. Billing stops, except for a 13, 1300 or 1800 number we keep for
      the holder of its enhanced rights of use. The number cools off for 6 months for an
      Australian number and 3 months for a New Zealand number before anyone
      can order it. The API has no undo. We skip a number Check Networks has
      suspended, one porting out to another provider, one a trunk presents as
      its default caller ID, one whose release is already asked for, and one
      whose end user has a financial hardship case open. Release that one on
      its own, with `endUserRequested`. Its result gives the reason. Each release
      then runs shortly after, as a single one does.
    - `route` sends every number straight to `trunk`, a `sipUsername`. Each
      number gets its own routing, so the rest of its block is untouched. This
      replaces any failover, time-of-day or geographic routing the number had.
    - `emergencyAddress` lists every number at `emergencyAddressId`. A spare
      number takes it at once. For a number in use, we change its IPND record
      shortly after, as with `PATCH /numbers/{number}`.

    We skip a number that is not yours. `Idempotency-Key` is required. Without
    one the call answers `400`. A retry with the same key returns the first
    call's job instead of releasing or routing again.

    The call does the work before it answers. It answers `202` with the job,
    `done`, and every number's result. Read it again with
    `GET /numbers/bulk/{jobId}`. We save the job as each number is done. A
    call that stops part way leaves a job that reads `running`, with the
    results of the numbers it reached.

    Args:
        idempotency_key (str | Unset):
        body (BulkNumbersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkNumbersResponse202 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BulkNumbersBody,
    idempotency_key: str | Unset = UNSET,

) -> BulkNumbersResponse202 | Error | None:
    """ Change Many Numbers

     >**Required Scope(s):** voice:update, and voice:delete for `release`

    Releases, routes or re-addresses up to 100 numbers in one call. Each number
    goes through the same checks as the single call and gets its own result.
    One refused number never stops the rest.

    - `release` works as `DELETE /numbers/{number}`, which says what a release
      does. Billing stops, except for a 13, 1300 or 1800 number we keep for
      the holder of its enhanced rights of use. The number cools off for 6 months for an
      Australian number and 3 months for a New Zealand number before anyone
      can order it. The API has no undo. We skip a number Check Networks has
      suspended, one porting out to another provider, one a trunk presents as
      its default caller ID, one whose release is already asked for, and one
      whose end user has a financial hardship case open. Release that one on
      its own, with `endUserRequested`. Its result gives the reason. Each release
      then runs shortly after, as a single one does.
    - `route` sends every number straight to `trunk`, a `sipUsername`. Each
      number gets its own routing, so the rest of its block is untouched. This
      replaces any failover, time-of-day or geographic routing the number had.
    - `emergencyAddress` lists every number at `emergencyAddressId`. A spare
      number takes it at once. For a number in use, we change its IPND record
      shortly after, as with `PATCH /numbers/{number}`.

    We skip a number that is not yours. `Idempotency-Key` is required. Without
    one the call answers `400`. A retry with the same key returns the first
    call's job instead of releasing or routing again.

    The call does the work before it answers. It answers `202` with the job,
    `done`, and every number's result. Read it again with
    `GET /numbers/bulk/{jobId}`. We save the job as each number is done. A
    call that stops part way leaves a job that reads `running`, with the
    results of the numbers it reached.

    Args:
        idempotency_key (str | Unset):
        body (BulkNumbersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkNumbersResponse202 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
