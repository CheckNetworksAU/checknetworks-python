from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.service_types import ServiceTypes
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["location_ref"] = location_ref

    params["locId"] = loc_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/product_qualification/service_types",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ServiceTypes | None:
    if response.status_code == 200:
        response_200 = ServiceTypes.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ServiceTypes]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,

) -> Response[Error | ServiceTypes]:
    """ Eligible Service Types

     >**Required Scope(s):** data:read

    Returns the Service Types your account can order from Check Networks at a
    Location, in the Qualify Service Types document and without a
    `result` wrapper. It covers TC4 only. You never order Enterprise Ethernet
    through this endpoint.

    `Layer 3 - IPoE` is available at every serviceable location.
    `Layer 2 - TC4` is listed when your interconnect covers the location's
    POI.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceTypes]
     """


    kwargs = _get_kwargs(
        location_ref=location_ref,
loc_id=loc_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,

) -> Error | ServiceTypes | None:
    """ Eligible Service Types

     >**Required Scope(s):** data:read

    Returns the Service Types your account can order from Check Networks at a
    Location, in the Qualify Service Types document and without a
    `result` wrapper. It covers TC4 only. You never order Enterprise Ethernet
    through this endpoint.

    `Layer 3 - IPoE` is available at every serviceable location.
    `Layer 2 - TC4` is listed when your interconnect covers the location's
    POI.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceTypes
     """


    return sync_detailed(
        client=client,
location_ref=location_ref,
loc_id=loc_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,

) -> Response[Error | ServiceTypes]:
    """ Eligible Service Types

     >**Required Scope(s):** data:read

    Returns the Service Types your account can order from Check Networks at a
    Location, in the Qualify Service Types document and without a
    `result` wrapper. It covers TC4 only. You never order Enterprise Ethernet
    through this endpoint.

    `Layer 3 - IPoE` is available at every serviceable location.
    `Layer 2 - TC4` is listed when your interconnect covers the location's
    POI.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceTypes]
     """


    kwargs = _get_kwargs(
        location_ref=location_ref,
loc_id=loc_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,

) -> Error | ServiceTypes | None:
    """ Eligible Service Types

     >**Required Scope(s):** data:read

    Returns the Service Types your account can order from Check Networks at a
    Location, in the Qualify Service Types document and without a
    `result` wrapper. It covers TC4 only. You never order Enterprise Ethernet
    through this endpoint.

    `Layer 3 - IPoE` is available at every serviceable location.
    `Layer 2 - TC4` is listed when your interconnect covers the location's
    POI.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceTypes
     """


    return (await asyncio_detailed(
        client=client,
location_ref=location_ref,
loc_id=loc_id,

    )).parsed
