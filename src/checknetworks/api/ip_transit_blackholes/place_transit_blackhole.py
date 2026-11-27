from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.place_transit_blackhole_body import PlaceTransitBlackholeBody
from ...models.place_transit_blackhole_response_201 import PlaceTransitBlackholeResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    body: PlaceTransitBlackholeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/services/{service_number}/blackholes".format(service_number=quote(str(service_number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PlaceTransitBlackholeResponse201 | None:
    if response.status_code == 201:
        response_201 = PlaceTransitBlackholeResponse201.from_dict(response.json())



        return response_201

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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PlaceTransitBlackholeResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PlaceTransitBlackholeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PlaceTransitBlackholeResponse201]:
    """ Blackhole an Address (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet: this
    endpoint answers `404` and `transit:create` cannot be granted until it is.

    >**Required Scope(s):** transit:create

    Drop all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. The traffic is dropped at our border within a
    minute or two. It is not signalled to our upstream carriers.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR), which is asked when you place
        the blackhole. Any other address is refused, and so is every address
        if the registry cannot be reached: try again, or signal the blackhole
        over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then;
        place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PlaceTransitBlackholeResponse201]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PlaceTransitBlackholeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PlaceTransitBlackholeResponse201 | None:
    """ Blackhole an Address (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet: this
    endpoint answers `404` and `transit:create` cannot be granted until it is.

    >**Required Scope(s):** transit:create

    Drop all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. The traffic is dropped at our border within a
    minute or two. It is not signalled to our upstream carriers.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR), which is asked when you place
        the blackhole. Any other address is refused, and so is every address
        if the registry cannot be reached: try again, or signal the blackhole
        over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then;
        place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PlaceTransitBlackholeResponse201
     """


    return sync_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PlaceTransitBlackholeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PlaceTransitBlackholeResponse201]:
    """ Blackhole an Address (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet: this
    endpoint answers `404` and `transit:create` cannot be granted until it is.

    >**Required Scope(s):** transit:create

    Drop all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. The traffic is dropped at our border within a
    minute or two. It is not signalled to our upstream carriers.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR), which is asked when you place
        the blackhole. Any other address is refused, and so is every address
        if the registry cannot be reached: try again, or signal the blackhole
        over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then;
        place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PlaceTransitBlackholeResponse201]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    body: PlaceTransitBlackholeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PlaceTransitBlackholeResponse201 | None:
    """ Blackhole an Address (Not Available Yet)

     **Not available yet.** IP transit is not offered by API yet: this
    endpoint answers `404` and `transit:create` cannot be granted until it is.

    >**Required Scope(s):** transit:create

    Drop all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. The traffic is dropped at our border within a
    minute or two. It is not signalled to our upstream carriers.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR), which is asked when you place
        the blackhole. Any other address is refused, and so is every address
        if the registry cannot be reached: try again, or signal the blackhole
        over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then;
        place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PlaceTransitBlackholeResponse201
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
