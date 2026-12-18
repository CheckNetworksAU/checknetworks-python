from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.hold_number_body import HoldNumberBody
from ...models.hold_number_response_201 import HoldNumberResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: HoldNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/numbers/holds",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | HoldNumberResponse201 | None:
    if response.status_code == 201:
        response_201 = HoldNumberResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | HoldNumberResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: HoldNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HoldNumberResponse201]:
    """ Hold a Number

     >**Required Scope(s):** voice:create

    Holds one of our numbers from `GET /numbers/available` (a `stock` single)
    for 24 hours while you finish the order. Picking a number in the portal
    does the same. Nobody else can take it while it is held. Order it with
    `POST /numbers` and the `holdId`. A hold cannot be extended. Once
    `heldUntil` passes, the order answers `422` with the code `hold_expired`.
    You can hold the number again if it is still free.

    Your account may hold 50 numbers at once, counting numbers being
    ordered. A hold past that answers `409` saying so. It keeps answering
    that until one of them is ordered or its hold ends. Ask us if you need
    more. A `409` also means somebody else has just taken the number.

    Args:
        idempotency_key (str | Unset):
        body (HoldNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HoldNumberResponse201]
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
    body: HoldNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | HoldNumberResponse201 | None:
    """ Hold a Number

     >**Required Scope(s):** voice:create

    Holds one of our numbers from `GET /numbers/available` (a `stock` single)
    for 24 hours while you finish the order. Picking a number in the portal
    does the same. Nobody else can take it while it is held. Order it with
    `POST /numbers` and the `holdId`. A hold cannot be extended. Once
    `heldUntil` passes, the order answers `422` with the code `hold_expired`.
    You can hold the number again if it is still free.

    Your account may hold 50 numbers at once, counting numbers being
    ordered. A hold past that answers `409` saying so. It keeps answering
    that until one of them is ordered or its hold ends. Ask us if you need
    more. A `409` also means somebody else has just taken the number.

    Args:
        idempotency_key (str | Unset):
        body (HoldNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HoldNumberResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: HoldNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HoldNumberResponse201]:
    """ Hold a Number

     >**Required Scope(s):** voice:create

    Holds one of our numbers from `GET /numbers/available` (a `stock` single)
    for 24 hours while you finish the order. Picking a number in the portal
    does the same. Nobody else can take it while it is held. Order it with
    `POST /numbers` and the `holdId`. A hold cannot be extended. Once
    `heldUntil` passes, the order answers `422` with the code `hold_expired`.
    You can hold the number again if it is still free.

    Your account may hold 50 numbers at once, counting numbers being
    ordered. A hold past that answers `409` saying so. It keeps answering
    that until one of them is ordered or its hold ends. Ask us if you need
    more. A `409` also means somebody else has just taken the number.

    Args:
        idempotency_key (str | Unset):
        body (HoldNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HoldNumberResponse201]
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
    body: HoldNumberBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | HoldNumberResponse201 | None:
    """ Hold a Number

     >**Required Scope(s):** voice:create

    Holds one of our numbers from `GET /numbers/available` (a `stock` single)
    for 24 hours while you finish the order. Picking a number in the portal
    does the same. Nobody else can take it while it is held. Order it with
    `POST /numbers` and the `holdId`. A hold cannot be extended. Once
    `heldUntil` passes, the order answers `422` with the code `hold_expired`.
    You can hold the number again if it is still free.

    Your account may hold 50 numbers at once, counting numbers being
    ordered. A hold past that answers `409` saying so. It keeps answering
    that until one of them is ordered or its hold ends. Ask us if you need
    more. A `409` also means somebody else has just taken the number.

    Args:
        idempotency_key (str | Unset):
        body (HoldNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HoldNumberResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
