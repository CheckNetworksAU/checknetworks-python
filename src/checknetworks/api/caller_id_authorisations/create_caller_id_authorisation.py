from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_caller_id_authorisation_body import CreateCallerIdAuthorisationBody
from ...models.create_caller_id_authorisation_response_201 import CreateCallerIdAuthorisationResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateCallerIdAuthorisationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/caller-id-authorisations",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateCallerIdAuthorisationResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateCallerIdAuthorisationResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateCallerIdAuthorisationResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCallerIdAuthorisationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateCallerIdAuthorisationResponse201 | Error]:
    """ Request a Caller ID Authorisation

     >**Required Scope(s):** voice:create

    Ask to present a number your account does not hold as a trunk's caller
    ID. Send `multipart/form-data` with the number, why you need it, and
    proof that you may use it. The proof is a PDF, PNG or JPEG up to 8 MB,
    such as a recent bill for the number. We review it and email the
    account's technical contact, or its notification address, with the
    outcome. The decision also sends `callerId.statusChanged`. To ask for
    many numbers or a range in one call, use
    `POST /caller-id-authorisations/bulk`.

    A 422 on `number` means one of three things. The number is a 13, 1300,
    1800 or 1900 number, which can never be presented. Or your account can
    already present it. Or a request for it is already pending.

    The proof is virus-scanned. A 422 on `evidence` also means it failed the
    scan, or our scanner can't be reached just now: send it again in a few
    minutes.

    Args:
        idempotency_key (str | Unset):
        body (CreateCallerIdAuthorisationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCallerIdAuthorisationResponse201 | Error]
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
    body: CreateCallerIdAuthorisationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateCallerIdAuthorisationResponse201 | Error | None:
    """ Request a Caller ID Authorisation

     >**Required Scope(s):** voice:create

    Ask to present a number your account does not hold as a trunk's caller
    ID. Send `multipart/form-data` with the number, why you need it, and
    proof that you may use it. The proof is a PDF, PNG or JPEG up to 8 MB,
    such as a recent bill for the number. We review it and email the
    account's technical contact, or its notification address, with the
    outcome. The decision also sends `callerId.statusChanged`. To ask for
    many numbers or a range in one call, use
    `POST /caller-id-authorisations/bulk`.

    A 422 on `number` means one of three things. The number is a 13, 1300,
    1800 or 1900 number, which can never be presented. Or your account can
    already present it. Or a request for it is already pending.

    The proof is virus-scanned. A 422 on `evidence` also means it failed the
    scan, or our scanner can't be reached just now: send it again in a few
    minutes.

    Args:
        idempotency_key (str | Unset):
        body (CreateCallerIdAuthorisationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCallerIdAuthorisationResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCallerIdAuthorisationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateCallerIdAuthorisationResponse201 | Error]:
    """ Request a Caller ID Authorisation

     >**Required Scope(s):** voice:create

    Ask to present a number your account does not hold as a trunk's caller
    ID. Send `multipart/form-data` with the number, why you need it, and
    proof that you may use it. The proof is a PDF, PNG or JPEG up to 8 MB,
    such as a recent bill for the number. We review it and email the
    account's technical contact, or its notification address, with the
    outcome. The decision also sends `callerId.statusChanged`. To ask for
    many numbers or a range in one call, use
    `POST /caller-id-authorisations/bulk`.

    A 422 on `number` means one of three things. The number is a 13, 1300,
    1800 or 1900 number, which can never be presented. Or your account can
    already present it. Or a request for it is already pending.

    The proof is virus-scanned. A 422 on `evidence` also means it failed the
    scan, or our scanner can't be reached just now: send it again in a few
    minutes.

    Args:
        idempotency_key (str | Unset):
        body (CreateCallerIdAuthorisationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCallerIdAuthorisationResponse201 | Error]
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
    body: CreateCallerIdAuthorisationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateCallerIdAuthorisationResponse201 | Error | None:
    """ Request a Caller ID Authorisation

     >**Required Scope(s):** voice:create

    Ask to present a number your account does not hold as a trunk's caller
    ID. Send `multipart/form-data` with the number, why you need it, and
    proof that you may use it. The proof is a PDF, PNG or JPEG up to 8 MB,
    such as a recent bill for the number. We review it and email the
    account's technical contact, or its notification address, with the
    outcome. The decision also sends `callerId.statusChanged`. To ask for
    many numbers or a range in one call, use
    `POST /caller-id-authorisations/bulk`.

    A 422 on `number` means one of three things. The number is a 13, 1300,
    1800 or 1900 number, which can never be presented. Or your account can
    already present it. Or a request for it is already pending.

    The proof is virus-scanned. A 422 on `evidence` also means it failed the
    scan, or our scanner can't be reached just now: send it again in a few
    minutes.

    Args:
        idempotency_key (str | Unset):
        body (CreateCallerIdAuthorisationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCallerIdAuthorisationResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
