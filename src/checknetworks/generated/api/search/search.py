from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.search_response_200 import SearchResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str,
    types: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["types"] = types


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SearchResponse200 | None:
    if response.status_code == 200:
        response_200 = SearchResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SearchResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    q: str,
    types: str | Unset = UNSET,

) -> Response[Error | SearchResponse200]:
    """ Search Your Records

     >**Required Scope(s):** none; each type needs its own read scope

    Find the number, trunk, data service, order, end user, port, emergency
    address, ticket or invoice for a phone number, email, name or
    reference in one call, as the portal's header search does, with the
    same matches. Up to 5 hits of each type, in this order of types.

    | Type | Matches | Needs |
    |---|---|---|
    | `number` | the number in any format, or its alias | voice:read |
    | `trunk` | its handle, alias or SIP username | voice:read |
    | `dataService` | its service id, address, username or your reference | data:read |
    | `order` | its PND, the carrier's ORD, or your reference | data:read |
    | `endUser` | name, number, email or phone | end-users:read |
    | `port` | its reference, the carrier's, or a number in it | voice:read |
    | `emergencyAddress` | its label, customer name or street | voice:read |
    | `ticket` | its reference or subject | tickets:read |
    | `invoice` | its number (issued, paid or void) | billing:read |

    Without `types`, every type the key holds the scope for is searched, and
    the rest are left out. A type named in `types` without its scope is
    refused with `403`, as is a key that holds none of these scopes.

    An end user whose contact details a family violence safety record
    withholds is found by name or number only, never by email or phone, and
    a hit never shows a contact.

    `href` is the API call that reads the hit, or null where there is none:
    a port, a residential line, and an order not yet placed with the
    carrier.

    Args:
        q (str):
        types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
types=types,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    q: str,
    types: str | Unset = UNSET,

) -> Error | SearchResponse200 | None:
    """ Search Your Records

     >**Required Scope(s):** none; each type needs its own read scope

    Find the number, trunk, data service, order, end user, port, emergency
    address, ticket or invoice for a phone number, email, name or
    reference in one call, as the portal's header search does, with the
    same matches. Up to 5 hits of each type, in this order of types.

    | Type | Matches | Needs |
    |---|---|---|
    | `number` | the number in any format, or its alias | voice:read |
    | `trunk` | its handle, alias or SIP username | voice:read |
    | `dataService` | its service id, address, username or your reference | data:read |
    | `order` | its PND, the carrier's ORD, or your reference | data:read |
    | `endUser` | name, number, email or phone | end-users:read |
    | `port` | its reference, the carrier's, or a number in it | voice:read |
    | `emergencyAddress` | its label, customer name or street | voice:read |
    | `ticket` | its reference or subject | tickets:read |
    | `invoice` | its number (issued, paid or void) | billing:read |

    Without `types`, every type the key holds the scope for is searched, and
    the rest are left out. A type named in `types` without its scope is
    refused with `403`, as is a key that holds none of these scopes.

    An end user whose contact details a family violence safety record
    withholds is found by name or number only, never by email or phone, and
    a hit never shows a contact.

    `href` is the API call that reads the hit, or null where there is none:
    a port, a residential line, and an order not yet placed with the
    carrier.

    Args:
        q (str):
        types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchResponse200
     """


    return sync_detailed(
        client=client,
q=q,
types=types,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str,
    types: str | Unset = UNSET,

) -> Response[Error | SearchResponse200]:
    """ Search Your Records

     >**Required Scope(s):** none; each type needs its own read scope

    Find the number, trunk, data service, order, end user, port, emergency
    address, ticket or invoice for a phone number, email, name or
    reference in one call, as the portal's header search does, with the
    same matches. Up to 5 hits of each type, in this order of types.

    | Type | Matches | Needs |
    |---|---|---|
    | `number` | the number in any format, or its alias | voice:read |
    | `trunk` | its handle, alias or SIP username | voice:read |
    | `dataService` | its service id, address, username or your reference | data:read |
    | `order` | its PND, the carrier's ORD, or your reference | data:read |
    | `endUser` | name, number, email or phone | end-users:read |
    | `port` | its reference, the carrier's, or a number in it | voice:read |
    | `emergencyAddress` | its label, customer name or street | voice:read |
    | `ticket` | its reference or subject | tickets:read |
    | `invoice` | its number (issued, paid or void) | billing:read |

    Without `types`, every type the key holds the scope for is searched, and
    the rest are left out. A type named in `types` without its scope is
    refused with `403`, as is a key that holds none of these scopes.

    An end user whose contact details a family violence safety record
    withholds is found by name or number only, never by email or phone, and
    a hit never shows a contact.

    `href` is the API call that reads the hit, or null where there is none:
    a port, a residential line, and an order not yet placed with the
    carrier.

    Args:
        q (str):
        types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
types=types,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str,
    types: str | Unset = UNSET,

) -> Error | SearchResponse200 | None:
    """ Search Your Records

     >**Required Scope(s):** none; each type needs its own read scope

    Find the number, trunk, data service, order, end user, port, emergency
    address, ticket or invoice for a phone number, email, name or
    reference in one call, as the portal's header search does, with the
    same matches. Up to 5 hits of each type, in this order of types.

    | Type | Matches | Needs |
    |---|---|---|
    | `number` | the number in any format, or its alias | voice:read |
    | `trunk` | its handle, alias or SIP username | voice:read |
    | `dataService` | its service id, address, username or your reference | data:read |
    | `order` | its PND, the carrier's ORD, or your reference | data:read |
    | `endUser` | name, number, email or phone | end-users:read |
    | `port` | its reference, the carrier's, or a number in it | voice:read |
    | `emergencyAddress` | its label, customer name or street | voice:read |
    | `ticket` | its reference or subject | tickets:read |
    | `invoice` | its number (issued, paid or void) | billing:read |

    Without `types`, every type the key holds the scope for is searched, and
    the rest are left out. A type named in `types` without its scope is
    refused with `403`, as is a key that holds none of these scopes.

    An end user whose contact details a family violence safety record
    withholds is found by name or number only, never by email or phone, and
    a hit never shows a contact.

    `href` is the API call that reads the hit, or null where there is none:
    a port, a residential line, and an order not yet placed with the
    carrier.

    Args:
        q (str):
        types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchResponse200
     """


    return (await asyncio_detailed(
        client=client,
q=q,
types=types,

    )).parsed
