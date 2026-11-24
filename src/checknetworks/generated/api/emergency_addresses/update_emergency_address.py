from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.emergency_address import EmergencyAddress
from ...models.error import Error
from ...models.update_emergency_address_response_200 import UpdateEmergencyAddressResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: EmergencyAddress,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/emergency-addresses/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | UpdateEmergencyAddressResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEmergencyAddressResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | UpdateEmergencyAddressResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: EmergencyAddress,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEmergencyAddressResponse200]:
    """ Update an Emergency Address

     >**Required Scope(s):** voice:update

    Send only the fields to change; the others are kept. The address that
    results is checked whole, as on create. A change to an address your
    numbers are listed at is lodged with the emergency register for each of
    them.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (EmergencyAddress): The address emergency services are given for a number, with the
            customer it is listed under. In Australia this is the number's IPND (Integrated Public
            Number Database) listing, and every Australian number needs one linked before it can be
            routed. Link a number to an address with `emergencyAddressId` on `PATCH
            /numbers/{number}`. Fields are the IPND's own, with its lengths.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEmergencyAddressResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: EmergencyAddress,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEmergencyAddressResponse200 | None:
    """ Update an Emergency Address

     >**Required Scope(s):** voice:update

    Send only the fields to change; the others are kept. The address that
    results is checked whole, as on create. A change to an address your
    numbers are listed at is lodged with the emergency register for each of
    them.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (EmergencyAddress): The address emergency services are given for a number, with the
            customer it is listed under. In Australia this is the number's IPND (Integrated Public
            Number Database) listing, and every Australian number needs one linked before it can be
            routed. Link a number to an address with `emergencyAddressId` on `PATCH
            /numbers/{number}`. Fields are the IPND's own, with its lengths.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEmergencyAddressResponse200
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: EmergencyAddress,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEmergencyAddressResponse200]:
    """ Update an Emergency Address

     >**Required Scope(s):** voice:update

    Send only the fields to change; the others are kept. The address that
    results is checked whole, as on create. A change to an address your
    numbers are listed at is lodged with the emergency register for each of
    them.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (EmergencyAddress): The address emergency services are given for a number, with the
            customer it is listed under. In Australia this is the number's IPND (Integrated Public
            Number Database) listing, and every Australian number needs one linked before it can be
            routed. Link a number to an address with `emergencyAddressId` on `PATCH
            /numbers/{number}`. Fields are the IPND's own, with its lengths.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEmergencyAddressResponse200]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: EmergencyAddress,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEmergencyAddressResponse200 | None:
    """ Update an Emergency Address

     >**Required Scope(s):** voice:update

    Send only the fields to change; the others are kept. The address that
    results is checked whole, as on create. A change to an address your
    numbers are listed at is lodged with the emergency register for each of
    them.

    Args:
        id (UUID):
        idempotency_key (str | Unset):
        body (EmergencyAddress): The address emergency services are given for a number, with the
            customer it is listed under. In Australia this is the number's IPND (Integrated Public
            Number Database) listing, and every Australian number needs one linked before it can be
            routed. Link a number to an address with `emergencyAddressId` on `PATCH
            /numbers/{number}`. Fields are the IPND's own, with its lengths.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEmergencyAddressResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
