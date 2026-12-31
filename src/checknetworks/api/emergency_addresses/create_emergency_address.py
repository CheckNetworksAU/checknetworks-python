from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_emergency_address_body import CreateEmergencyAddressBody
from ...models.create_emergency_address_response_201 import CreateEmergencyAddressResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateEmergencyAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/emergency-addresses",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEmergencyAddressResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEmergencyAddressResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEmergencyAddressResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEmergencyAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEmergencyAddressResponse201 | Error]:
    """ Create an Emergency Address

     >**Required Scope(s):** voice:create

    Creates an emergency address. We lodge it with the emergency register when
    you link a number to it.

    For a New Zealand number, send `country` `NZ` with the billing name
    (`customer.name1`) and the street address. Leave `listing`,
    `directoryAddress` and the customer's contact fields out: a New Zealand
    address holds no contact. Every New Zealand address is recorded
    `nomadic`, so `usage` is not yours to set: a value sent is ignored.

    To fill the address from an address search, send the `gnafId` of a
    `GET /addresses/search` result as `serviceAddress.gnafPid`. For a separate
    directory listing, send it as `directoryAddress.gnafPid`. Send no other
    address fields. We fill in the building, unit, level, street number,
    street name and type, locality, state and postcode in the shape the
    emergency register needs, as the portal does. A field you send beside the
    PID wins.

    Args:
        idempotency_key (str | Unset):
        body (CreateEmergencyAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEmergencyAddressResponse201 | Error]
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
    body: CreateEmergencyAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEmergencyAddressResponse201 | Error | None:
    """ Create an Emergency Address

     >**Required Scope(s):** voice:create

    Creates an emergency address. We lodge it with the emergency register when
    you link a number to it.

    For a New Zealand number, send `country` `NZ` with the billing name
    (`customer.name1`) and the street address. Leave `listing`,
    `directoryAddress` and the customer's contact fields out: a New Zealand
    address holds no contact. Every New Zealand address is recorded
    `nomadic`, so `usage` is not yours to set: a value sent is ignored.

    To fill the address from an address search, send the `gnafId` of a
    `GET /addresses/search` result as `serviceAddress.gnafPid`. For a separate
    directory listing, send it as `directoryAddress.gnafPid`. Send no other
    address fields. We fill in the building, unit, level, street number,
    street name and type, locality, state and postcode in the shape the
    emergency register needs, as the portal does. A field you send beside the
    PID wins.

    Args:
        idempotency_key (str | Unset):
        body (CreateEmergencyAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEmergencyAddressResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEmergencyAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEmergencyAddressResponse201 | Error]:
    """ Create an Emergency Address

     >**Required Scope(s):** voice:create

    Creates an emergency address. We lodge it with the emergency register when
    you link a number to it.

    For a New Zealand number, send `country` `NZ` with the billing name
    (`customer.name1`) and the street address. Leave `listing`,
    `directoryAddress` and the customer's contact fields out: a New Zealand
    address holds no contact. Every New Zealand address is recorded
    `nomadic`, so `usage` is not yours to set: a value sent is ignored.

    To fill the address from an address search, send the `gnafId` of a
    `GET /addresses/search` result as `serviceAddress.gnafPid`. For a separate
    directory listing, send it as `directoryAddress.gnafPid`. Send no other
    address fields. We fill in the building, unit, level, street number,
    street name and type, locality, state and postcode in the shape the
    emergency register needs, as the portal does. A field you send beside the
    PID wins.

    Args:
        idempotency_key (str | Unset):
        body (CreateEmergencyAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEmergencyAddressResponse201 | Error]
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
    body: CreateEmergencyAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEmergencyAddressResponse201 | Error | None:
    """ Create an Emergency Address

     >**Required Scope(s):** voice:create

    Creates an emergency address. We lodge it with the emergency register when
    you link a number to it.

    For a New Zealand number, send `country` `NZ` with the billing name
    (`customer.name1`) and the street address. Leave `listing`,
    `directoryAddress` and the customer's contact fields out: a New Zealand
    address holds no contact. Every New Zealand address is recorded
    `nomadic`, so `usage` is not yours to set: a value sent is ignored.

    To fill the address from an address search, send the `gnafId` of a
    `GET /addresses/search` result as `serviceAddress.gnafPid`. For a separate
    directory listing, send it as `directoryAddress.gnafPid`. Send no other
    address fields. We fill in the building, unit, level, street number,
    street name and type, locality, state and postcode in the shape the
    emergency register needs, as the portal does. A field you send beside the
    PID wins.

    Args:
        idempotency_key (str | Unset):
        body (CreateEmergencyAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEmergencyAddressResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
