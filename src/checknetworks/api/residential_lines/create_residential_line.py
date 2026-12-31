from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_residential_line_body import CreateResidentialLineBody
from ...models.create_residential_line_response_201 import CreateResidentialLineResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateResidentialLineBody,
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
        "url": "/residential-lines",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateResidentialLineResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateResidentialLineResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateResidentialLineResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateResidentialLineBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateResidentialLineResponse201 | Error]:
    """ Order a Residential Line

     >**Required Scope(s):** voice:create

    Orders a residential line on a plan. We lodge every residential number
    with the emergency register against a service address. So the order needs
    one of your emergency addresses. The answer gives it back for ordering the
    line's number.

    **The line bills from now.** It cannot make or receive calls until its
    number is ordered. It reads `awaitingNumber: true` until then. The answer
    carries the line's SIP password once. You cannot read it again.

    `externalRef` and `metadata` are yours to set, as on a trunk. A reference
    another of your trunks or lines holds is a 422, and no line is ordered.
    So is one an open bundle holds for a trunk it will set up. A retry after
    a lost answer can find the line with `GET
    /residential-lines?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateResidentialLineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateResidentialLineResponse201 | Error]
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
    body: CreateResidentialLineBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateResidentialLineResponse201 | Error | None:
    """ Order a Residential Line

     >**Required Scope(s):** voice:create

    Orders a residential line on a plan. We lodge every residential number
    with the emergency register against a service address. So the order needs
    one of your emergency addresses. The answer gives it back for ordering the
    line's number.

    **The line bills from now.** It cannot make or receive calls until its
    number is ordered. It reads `awaitingNumber: true` until then. The answer
    carries the line's SIP password once. You cannot read it again.

    `externalRef` and `metadata` are yours to set, as on a trunk. A reference
    another of your trunks or lines holds is a 422, and no line is ordered.
    So is one an open bundle holds for a trunk it will set up. A retry after
    a lost answer can find the line with `GET
    /residential-lines?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateResidentialLineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateResidentialLineResponse201 | Error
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
    body: CreateResidentialLineBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateResidentialLineResponse201 | Error]:
    """ Order a Residential Line

     >**Required Scope(s):** voice:create

    Orders a residential line on a plan. We lodge every residential number
    with the emergency register against a service address. So the order needs
    one of your emergency addresses. The answer gives it back for ordering the
    line's number.

    **The line bills from now.** It cannot make or receive calls until its
    number is ordered. It reads `awaitingNumber: true` until then. The answer
    carries the line's SIP password once. You cannot read it again.

    `externalRef` and `metadata` are yours to set, as on a trunk. A reference
    another of your trunks or lines holds is a 422, and no line is ordered.
    So is one an open bundle holds for a trunk it will set up. A retry after
    a lost answer can find the line with `GET
    /residential-lines?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateResidentialLineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateResidentialLineResponse201 | Error]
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
    body: CreateResidentialLineBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateResidentialLineResponse201 | Error | None:
    """ Order a Residential Line

     >**Required Scope(s):** voice:create

    Orders a residential line on a plan. We lodge every residential number
    with the emergency register against a service address. So the order needs
    one of your emergency addresses. The answer gives it back for ordering the
    line's number.

    **The line bills from now.** It cannot make or receive calls until its
    number is ordered. It reads `awaitingNumber: true` until then. The answer
    carries the line's SIP password once. You cannot read it again.

    `externalRef` and `metadata` are yours to set, as on a trunk. A reference
    another of your trunks or lines holds is a 422, and no line is ordered.
    So is one an open bundle holds for a trunk it will set up. A retry after
    a lost answer can find the line with `GET
    /residential-lines?externalRef=`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateResidentialLineBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateResidentialLineResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
