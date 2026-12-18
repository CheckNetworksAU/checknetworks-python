from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_pois_response_200 import GetDataPoisResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/pois",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataPoisResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataPoisResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataPoisResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataPoisResponse200]:
    """ List POIs With Your Services

     >**Required Scope(s):** data:read

    Lists the Points of Interconnect where your account has a live data
    service. Each shows how many of your services are live there, as the
    portal's Utilisation page lists them. Read a POI's utilisation with
    [Get POI Utilisation](#tag/Data-Utilisation/operation/get_data_poi_utilisation).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataPoisResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GetDataPoisResponse200 | None:
    """ List POIs With Your Services

     >**Required Scope(s):** data:read

    Lists the Points of Interconnect where your account has a live data
    service. Each shows how many of your services are live there, as the
    portal's Utilisation page lists them. Read a POI's utilisation with
    [Get POI Utilisation](#tag/Data-Utilisation/operation/get_data_poi_utilisation).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataPoisResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataPoisResponse200]:
    """ List POIs With Your Services

     >**Required Scope(s):** data:read

    Lists the Points of Interconnect where your account has a live data
    service. Each shows how many of your services are live there, as the
    portal's Utilisation page lists them. Read a POI's utilisation with
    [Get POI Utilisation](#tag/Data-Utilisation/operation/get_data_poi_utilisation).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataPoisResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GetDataPoisResponse200 | None:
    """ List POIs With Your Services

     >**Required Scope(s):** data:read

    Lists the Points of Interconnect where your account has a live data
    service. Each shows how many of your services are live there, as the
    portal's Utilisation page lists them. Read a POI's utilisation with
    [Get POI Utilisation](#tag/Data-Utilisation/operation/get_data_poi_utilisation).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataPoisResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
