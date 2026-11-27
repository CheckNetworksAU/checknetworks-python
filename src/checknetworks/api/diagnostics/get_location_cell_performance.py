from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_location_cell_performance_response_200 import GetLocationCellPerformanceResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    loc_id: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["locId"] = loc_id

    params["serviceRef"] = service_ref


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/diagnostics/cell_performance",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetLocationCellPerformanceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetLocationCellPerformanceResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetLocationCellPerformanceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,

) -> Response[Error | GetLocationCellPerformanceResponse200]:
    """ Retrieve the Fixed Wireless Cell Performance Report

     >**Required Scope(s):** data:read

    Used to retrieve the Fixed Wireless Cell Performance Report for a given premises or service. Either
    the `locId` or the `serviceRef` must be specified.

    Args:
        loc_id (str | Unset):
        service_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLocationCellPerformanceResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
service_ref=service_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,

) -> Error | GetLocationCellPerformanceResponse200 | None:
    """ Retrieve the Fixed Wireless Cell Performance Report

     >**Required Scope(s):** data:read

    Used to retrieve the Fixed Wireless Cell Performance Report for a given premises or service. Either
    the `locId` or the `serviceRef` must be specified.

    Args:
        loc_id (str | Unset):
        service_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLocationCellPerformanceResponse200
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
service_ref=service_ref,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,

) -> Response[Error | GetLocationCellPerformanceResponse200]:
    """ Retrieve the Fixed Wireless Cell Performance Report

     >**Required Scope(s):** data:read

    Used to retrieve the Fixed Wireless Cell Performance Report for a given premises or service. Either
    the `locId` or the `serviceRef` must be specified.

    Args:
        loc_id (str | Unset):
        service_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLocationCellPerformanceResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
service_ref=service_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,

) -> Error | GetLocationCellPerformanceResponse200 | None:
    """ Retrieve the Fixed Wireless Cell Performance Report

     >**Required Scope(s):** data:read

    Used to retrieve the Fixed Wireless Cell Performance Report for a given premises or service. Either
    the `locId` or the `serviceRef` must be specified.

    Args:
        loc_id (str | Unset):
        service_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLocationCellPerformanceResponse200
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
service_ref=service_ref,

    )).parsed
