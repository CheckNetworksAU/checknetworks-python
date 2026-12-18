from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bulk_create_caller_id_authorisations_body import BulkCreateCallerIdAuthorisationsBody
from ...models.bulk_create_caller_id_authorisations_response_201 import BulkCreateCallerIdAuthorisationsResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: BulkCreateCallerIdAuthorisationsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/caller-id-authorisations/bulk",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BulkCreateCallerIdAuthorisationsResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = BulkCreateCallerIdAuthorisationsResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BulkCreateCallerIdAuthorisationsResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkCreateCallerIdAuthorisationsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[BulkCreateCallerIdAuthorisationsResponse201 | Error]:
    """ Request Caller ID Authorisations for Many Numbers

     >**Required Scope(s):** voice:create

    Asks for up to 100 numbers at once, with one reason and one proof that
    covers them all. Send `multipart/form-data` with `numbers`, `ranges` or
    both. A range is every number from `from` to `to`, both the same length.
    We drop a number you send twice.

    Each number becomes its own request, as if sent to
    `POST /caller-id-authorisations`. We review and decide each one on its
    own, and each decision sends `callerId.statusChanged`. We email the
    account's technical contact, or its notification address, once for the
    whole call.

    We check every number first. One refused number refuses the call and
    makes no request. Its 422 names each refused number on `numbers.N`, where
    N counts your `numbers` first and then each range's numbers in order. A
    number is refused when it is not a phone number, or is a 13, 1300, 1800
    or 1900 number, which can never be presented. It is also refused when
    your account can already present it, or a request for it is already
    pending.

    A 422 on `numbers` or `ranges` means more than 100 numbers in all, none
    at all, or a range that is not one. A 422 on `evidence` means the proof
    is missing, too large or of the wrong type. It also means the proof failed
    the virus scan, or our scanner can't be reached just now: send it again in
    a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (BulkCreateCallerIdAuthorisationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkCreateCallerIdAuthorisationsResponse201 | Error]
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
    body: BulkCreateCallerIdAuthorisationsBody,
    idempotency_key: str | Unset = UNSET,

) -> BulkCreateCallerIdAuthorisationsResponse201 | Error | None:
    """ Request Caller ID Authorisations for Many Numbers

     >**Required Scope(s):** voice:create

    Asks for up to 100 numbers at once, with one reason and one proof that
    covers them all. Send `multipart/form-data` with `numbers`, `ranges` or
    both. A range is every number from `from` to `to`, both the same length.
    We drop a number you send twice.

    Each number becomes its own request, as if sent to
    `POST /caller-id-authorisations`. We review and decide each one on its
    own, and each decision sends `callerId.statusChanged`. We email the
    account's technical contact, or its notification address, once for the
    whole call.

    We check every number first. One refused number refuses the call and
    makes no request. Its 422 names each refused number on `numbers.N`, where
    N counts your `numbers` first and then each range's numbers in order. A
    number is refused when it is not a phone number, or is a 13, 1300, 1800
    or 1900 number, which can never be presented. It is also refused when
    your account can already present it, or a request for it is already
    pending.

    A 422 on `numbers` or `ranges` means more than 100 numbers in all, none
    at all, or a range that is not one. A 422 on `evidence` means the proof
    is missing, too large or of the wrong type. It also means the proof failed
    the virus scan, or our scanner can't be reached just now: send it again in
    a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (BulkCreateCallerIdAuthorisationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkCreateCallerIdAuthorisationsResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkCreateCallerIdAuthorisationsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[BulkCreateCallerIdAuthorisationsResponse201 | Error]:
    """ Request Caller ID Authorisations for Many Numbers

     >**Required Scope(s):** voice:create

    Asks for up to 100 numbers at once, with one reason and one proof that
    covers them all. Send `multipart/form-data` with `numbers`, `ranges` or
    both. A range is every number from `from` to `to`, both the same length.
    We drop a number you send twice.

    Each number becomes its own request, as if sent to
    `POST /caller-id-authorisations`. We review and decide each one on its
    own, and each decision sends `callerId.statusChanged`. We email the
    account's technical contact, or its notification address, once for the
    whole call.

    We check every number first. One refused number refuses the call and
    makes no request. Its 422 names each refused number on `numbers.N`, where
    N counts your `numbers` first and then each range's numbers in order. A
    number is refused when it is not a phone number, or is a 13, 1300, 1800
    or 1900 number, which can never be presented. It is also refused when
    your account can already present it, or a request for it is already
    pending.

    A 422 on `numbers` or `ranges` means more than 100 numbers in all, none
    at all, or a range that is not one. A 422 on `evidence` means the proof
    is missing, too large or of the wrong type. It also means the proof failed
    the virus scan, or our scanner can't be reached just now: send it again in
    a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (BulkCreateCallerIdAuthorisationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BulkCreateCallerIdAuthorisationsResponse201 | Error]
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
    body: BulkCreateCallerIdAuthorisationsBody,
    idempotency_key: str | Unset = UNSET,

) -> BulkCreateCallerIdAuthorisationsResponse201 | Error | None:
    """ Request Caller ID Authorisations for Many Numbers

     >**Required Scope(s):** voice:create

    Asks for up to 100 numbers at once, with one reason and one proof that
    covers them all. Send `multipart/form-data` with `numbers`, `ranges` or
    both. A range is every number from `from` to `to`, both the same length.
    We drop a number you send twice.

    Each number becomes its own request, as if sent to
    `POST /caller-id-authorisations`. We review and decide each one on its
    own, and each decision sends `callerId.statusChanged`. We email the
    account's technical contact, or its notification address, once for the
    whole call.

    We check every number first. One refused number refuses the call and
    makes no request. Its 422 names each refused number on `numbers.N`, where
    N counts your `numbers` first and then each range's numbers in order. A
    number is refused when it is not a phone number, or is a 13, 1300, 1800
    or 1900 number, which can never be presented. It is also refused when
    your account can already present it, or a request for it is already
    pending.

    A 422 on `numbers` or `ranges` means more than 100 numbers in all, none
    at all, or a range that is not one. A 422 on `evidence` means the proof
    is missing, too large or of the wrong type. It also means the proof failed
    the virus scan, or our scanner can't be reached just now: send it again in
    a few minutes.

    Args:
        idempotency_key (str | Unset):
        body (BulkCreateCallerIdAuthorisationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BulkCreateCallerIdAuthorisationsResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
