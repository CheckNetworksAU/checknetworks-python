from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_transit_filter_rebuild_response_200 import GetTransitFilterRebuildResponse200
from typing import cast



def _get_kwargs(
    service_number: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transit/services/{service_number}/filter-rebuild".format(service_number=quote(str(service_number), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTransitFilterRebuildResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTransitFilterRebuildResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTransitFilterRebuildResponse200]:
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

) -> Response[Error | GetTransitFilterRebuildResponse200]:
    """ Get the Last Filter Rebuild

     >**Required Scope(s):** transit:read

    When you last asked for the BGP session's route filter to be rebuilt,
    how that went, and when you can ask again. All null when you never have.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTransitFilterRebuildResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTransitFilterRebuildResponse200 | None:
    """ Get the Last Filter Rebuild

     >**Required Scope(s):** transit:read

    When you last asked for the BGP session's route filter to be rebuilt,
    how that went, and when you can ask again. All null when you never have.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTransitFilterRebuildResponse200
     """


    return sync_detailed(
        service_number=service_number,
client=client,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetTransitFilterRebuildResponse200]:
    """ Get the Last Filter Rebuild

     >**Required Scope(s):** transit:read

    When you last asked for the BGP session's route filter to be rebuilt,
    how that went, and when you can ask again. All null when you never have.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTransitFilterRebuildResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetTransitFilterRebuildResponse200 | None:
    """ Get the Last Filter Rebuild

     >**Required Scope(s):** transit:read

    When you last asked for the BGP session's route filter to be rebuilt,
    how that went, and when you can ask again. All null when you never have.

    Args:
        service_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTransitFilterRebuildResponse200
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,

    )).parsed
