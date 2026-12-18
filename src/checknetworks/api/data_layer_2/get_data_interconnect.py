from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_interconnect_response_200 import GetDataInterconnectResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    interconnect_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/interconnects/{interconnect_id}".format(interconnect_id=quote(str(interconnect_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataInterconnectResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataInterconnectResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataInterconnectResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    interconnect_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataInterconnectResponse200]:
    """ Retrieve an Interconnect

     >**Required Scope(s):** data:read

    One of your interconnects, as `GET /data/interconnects` lists it.

    Args:
        interconnect_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataInterconnectResponse200]
     """


    kwargs = _get_kwargs(
        interconnect_id=interconnect_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    interconnect_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataInterconnectResponse200 | None:
    """ Retrieve an Interconnect

     >**Required Scope(s):** data:read

    One of your interconnects, as `GET /data/interconnects` lists it.

    Args:
        interconnect_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataInterconnectResponse200
     """


    return sync_detailed(
        interconnect_id=interconnect_id,
client=client,

    ).parsed

async def asyncio_detailed(
    interconnect_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataInterconnectResponse200]:
    """ Retrieve an Interconnect

     >**Required Scope(s):** data:read

    One of your interconnects, as `GET /data/interconnects` lists it.

    Args:
        interconnect_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataInterconnectResponse200]
     """


    kwargs = _get_kwargs(
        interconnect_id=interconnect_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    interconnect_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataInterconnectResponse200 | None:
    """ Retrieve an Interconnect

     >**Required Scope(s):** data:read

    One of your interconnects, as `GET /data/interconnects` lists it.

    Args:
        interconnect_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataInterconnectResponse200
     """


    return (await asyncio_detailed(
        interconnect_id=interconnect_id,
client=client,

    )).parsed
