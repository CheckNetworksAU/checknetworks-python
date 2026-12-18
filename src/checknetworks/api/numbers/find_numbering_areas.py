from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.find_numbering_areas_response_200 import FindNumberingAreasResponse200
from typing import cast



def _get_kwargs(
    *,
    address: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["address"] = address


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/numbers/areas",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | FindNumberingAreasResponse200 | None:
    if response.status_code == 200:
        response_200 = FindNumberingAreasResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | FindNumberingAreasResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    address: str,

) -> Response[Error | FindNumberingAreasResponse200]:
    """ Find the Numbering Area for an Address

     >**Required Scope(s):** voice:read

    Returns the numbering areas (SZUs) that serve a street address, best match
    first. The portal's Order Numbers page finds them the same way. Use it to
    order a local number for a customer's address. Search for the address with
    `GET /addresses/search` and send its `fullAddress` as `address`. Pass the
    first `szu` to `GET /numbers/available`.

    This can take up to a minute. If the address is refused, the call answers
    `422` with the reason. If the areas cannot be looked up just now, it
    answers `503`.

    Args:
        address (str):  Example: 12 QUEEN ST, BRISBANE CITY QLD 4000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FindNumberingAreasResponse200]
     """


    kwargs = _get_kwargs(
        address=address,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    address: str,

) -> Error | FindNumberingAreasResponse200 | None:
    """ Find the Numbering Area for an Address

     >**Required Scope(s):** voice:read

    Returns the numbering areas (SZUs) that serve a street address, best match
    first. The portal's Order Numbers page finds them the same way. Use it to
    order a local number for a customer's address. Search for the address with
    `GET /addresses/search` and send its `fullAddress` as `address`. Pass the
    first `szu` to `GET /numbers/available`.

    This can take up to a minute. If the address is refused, the call answers
    `422` with the reason. If the areas cannot be looked up just now, it
    answers `503`.

    Args:
        address (str):  Example: 12 QUEEN ST, BRISBANE CITY QLD 4000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FindNumberingAreasResponse200
     """


    return sync_detailed(
        client=client,
address=address,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    address: str,

) -> Response[Error | FindNumberingAreasResponse200]:
    """ Find the Numbering Area for an Address

     >**Required Scope(s):** voice:read

    Returns the numbering areas (SZUs) that serve a street address, best match
    first. The portal's Order Numbers page finds them the same way. Use it to
    order a local number for a customer's address. Search for the address with
    `GET /addresses/search` and send its `fullAddress` as `address`. Pass the
    first `szu` to `GET /numbers/available`.

    This can take up to a minute. If the address is refused, the call answers
    `422` with the reason. If the areas cannot be looked up just now, it
    answers `503`.

    Args:
        address (str):  Example: 12 QUEEN ST, BRISBANE CITY QLD 4000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FindNumberingAreasResponse200]
     """


    kwargs = _get_kwargs(
        address=address,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    address: str,

) -> Error | FindNumberingAreasResponse200 | None:
    """ Find the Numbering Area for an Address

     >**Required Scope(s):** voice:read

    Returns the numbering areas (SZUs) that serve a street address, best match
    first. The portal's Order Numbers page finds them the same way. Use it to
    order a local number for a customer's address. Search for the address with
    `GET /addresses/search` and send its `fullAddress` as `address`. Pass the
    first `szu` to `GET /numbers/available`.

    This can take up to a minute. If the address is refused, the call answers
    `422` with the reason. If the areas cannot be looked up just now, it
    answers `503`.

    Args:
        address (str):  Example: 12 QUEEN ST, BRISBANE CITY QLD 4000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FindNumberingAreasResponse200
     """


    return (await asyncio_detailed(
        client=client,
address=address,

    )).parsed
