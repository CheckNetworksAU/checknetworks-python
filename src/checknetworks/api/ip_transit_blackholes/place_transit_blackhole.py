from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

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



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PlaceTransitBlackholeResponse201 | None:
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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PlaceTransitBlackholeResponse201]:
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
    """ Blackhole an Address

     >**Required Scope(s):** transit-blackholes:write

    Drops all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. We drop the traffic at our border within a
    minute or two. We do not signal it beyond our network.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR). We ask the registry when you
        place the blackhole. We refuse any other address. We refuse every
        address if we cannot reach the registry. Try again, or signal the
        blackhole over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then.
        Place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another. The blackhole list gives the service's
    `limit` and `maxExpiresInHours`.

    A refusal names why in the error's `code`, and the input it concerns in
    `fields`. None of these pass on a retry:

    | Code | Status | Field | Why |
    |---|---|---|---|
    | `not_an_address` | 422 | `address` | Not one IP address. |
    | `outside_prefixes` | 422 | `address` | Outside the service's prefixes and its AS-SET's routes. |
    | `gateway_address` | 422 | `address` | Our gateway or our side of your link. |
    | `already_blackholed` | 422 | `address` | Already blackholed. |
    | `expiry_too_long` | 422 | `expiresInHours` | Longer than the service allows. |
    | `limit_reached` | 422 | none | The service holds as many as it may. |
    | `not_live` | 422 | none | The service is not live. |

    `registry_unavailable` answers `503` with `Retry-After`: we could not
    reach the routing registry to check the address. Try again after the
    `Retry-After` seconds, or signal the blackhole over BGP.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    """ Blackhole an Address

     >**Required Scope(s):** transit-blackholes:write

    Drops all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. We drop the traffic at our border within a
    minute or two. We do not signal it beyond our network.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR). We ask the registry when you
        place the blackhole. We refuse any other address. We refuse every
        address if we cannot reach the registry. Try again, or signal the
        blackhole over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then.
        Place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another. The blackhole list gives the service's
    `limit` and `maxExpiresInHours`.

    A refusal names why in the error's `code`, and the input it concerns in
    `fields`. None of these pass on a retry:

    | Code | Status | Field | Why |
    |---|---|---|---|
    | `not_an_address` | 422 | `address` | Not one IP address. |
    | `outside_prefixes` | 422 | `address` | Outside the service's prefixes and its AS-SET's routes. |
    | `gateway_address` | 422 | `address` | Our gateway or our side of your link. |
    | `already_blackholed` | 422 | `address` | Already blackholed. |
    | `expiry_too_long` | 422 | `expiresInHours` | Longer than the service allows. |
    | `limit_reached` | 422 | none | The service holds as many as it may. |
    | `not_live` | 422 | none | The service is not live. |

    `registry_unavailable` answers `503` with `Retry-After`: we could not
    reach the routing registry to check the address. Try again after the
    `Retry-After` seconds, or signal the blackhole over BGP.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    """ Blackhole an Address

     >**Required Scope(s):** transit-blackholes:write

    Drops all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. We drop the traffic at our border within a
    minute or two. We do not signal it beyond our network.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR). We ask the registry when you
        place the blackhole. We refuse any other address. We refuse every
        address if we cannot reach the registry. Try again, or signal the
        blackhole over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then.
        Place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another. The blackhole list gives the service's
    `limit` and `maxExpiresInHours`.

    A refusal names why in the error's `code`, and the input it concerns in
    `fields`. None of these pass on a retry:

    | Code | Status | Field | Why |
    |---|---|---|---|
    | `not_an_address` | 422 | `address` | Not one IP address. |
    | `outside_prefixes` | 422 | `address` | Outside the service's prefixes and its AS-SET's routes. |
    | `gateway_address` | 422 | `address` | Our gateway or our side of your link. |
    | `already_blackholed` | 422 | `address` | Already blackholed. |
    | `expiry_too_long` | 422 | `expiresInHours` | Longer than the service allows. |
    | `limit_reached` | 422 | none | The service holds as many as it may. |
    | `not_live` | 422 | none | The service is not live. |

    `registry_unavailable` answers `503` with `Retry-After`: we could not
    reach the routing registry to check the address. Try again after the
    `Retry-After` seconds, or signal the blackhole over BGP.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    """ Blackhole an Address

     >**Required Scope(s):** transit-blackholes:write

    Drops all traffic to one of the service's addresses, to stop an attack on
    it reaching your service. We drop the traffic at our border within a
    minute or two. We do not signal it beyond our network.

    The blackhole must be:
      - **One address**, IPv4 or IPv6, with no prefix length.
      - **Inside one of the service's own prefixes.** For a BGP service
        ordered with an AS-SET, that includes any route registered under the
        AS-SET in the routing registry (IRR). We ask the registry when you
        place the blackhole. We refuse any other address. We refuse every
        address if we cannot reach the registry. Try again, or signal the
        blackhole over BGP.
      - **On a live service.**
      - **Given an expiry**, of at most 24 hours. It lifts by itself then.
        Place it again if the attack is still running.

    A service holds at most 10 blackholes at once. Release one, or wait for
    one to expire, to place another. The blackhole list gives the service's
    `limit` and `maxExpiresInHours`.

    A refusal names why in the error's `code`, and the input it concerns in
    `fields`. None of these pass on a retry:

    | Code | Status | Field | Why |
    |---|---|---|---|
    | `not_an_address` | 422 | `address` | Not one IP address. |
    | `outside_prefixes` | 422 | `address` | Outside the service's prefixes and its AS-SET's routes. |
    | `gateway_address` | 422 | `address` | Our gateway or our side of your link. |
    | `already_blackholed` | 422 | `address` | Already blackholed. |
    | `expiry_too_long` | 422 | `expiresInHours` | Longer than the service allows. |
    | `limit_reached` | 422 | none | The service holds as many as it may. |
    | `not_live` | 422 | none | The service is not live. |

    `registry_unavailable` answers `503` with `Retry-After`: we could not
    reach the routing registry to check the address. Try again after the
    `Retry-After` seconds, or signal the blackhole over BGP.

    Args:
        service_number (str):
        idempotency_key (str | Unset):
        body (PlaceTransitBlackholeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PlaceTransitBlackholeResponse201
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
