from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_geographic_address import OpticommGeographicAddress
from typing import cast



def _get_kwargs(
    opc_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/geographicAddress/{opc_id}".format(opc_id=quote(str(opc_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommGeographicAddress | None:
    if response.status_code == 200:
        response_200 = OpticommGeographicAddress.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommGeographicAddress]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    opc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommGeographicAddress]:
    """ Return Geographic Address by ID

     >**Required Scope(s):** data:read

    Returns one Opticomm property by its OPC #, as the carrier's own
    `geographicAddress` document. An unknown id and a malformed id both
    answer 404.

    Args:
        opc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommGeographicAddress]
     """


    kwargs = _get_kwargs(
        opc_id=opc_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    opc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommGeographicAddress | None:
    """ Return Geographic Address by ID

     >**Required Scope(s):** data:read

    Returns one Opticomm property by its OPC #, as the carrier's own
    `geographicAddress` document. An unknown id and a malformed id both
    answer 404.

    Args:
        opc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommGeographicAddress
     """


    return sync_detailed(
        opc_id=opc_id,
client=client,

    ).parsed

async def asyncio_detailed(
    opc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommGeographicAddress]:
    """ Return Geographic Address by ID

     >**Required Scope(s):** data:read

    Returns one Opticomm property by its OPC #, as the carrier's own
    `geographicAddress` document. An unknown id and a malformed id both
    answer 404.

    Args:
        opc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommGeographicAddress]
     """


    kwargs = _get_kwargs(
        opc_id=opc_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    opc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | OpticommGeographicAddress | None:
    """ Return Geographic Address by ID

     >**Required Scope(s):** data:read

    Returns one Opticomm property by its OPC #, as the carrier's own
    `geographicAddress` document. An unknown id and a malformed id both
    answer 404.

    Args:
        opc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommGeographicAddress
     """


    return (await asyncio_detailed(
        opc_id=opc_id,
client=client,

    )).parsed
