from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.nbn_enterprise_ethernet_qualification import NbnEnterpriseEthernetQualification
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["loc_id"] = loc_id

    params["locId"] = locId


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/service_qualification/enterprise_ethernet",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | NbnEnterpriseEthernetQualification | None:
    if response.status_code == 200:
        response_200 = NbnEnterpriseEthernetQualification.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | NbnEnterpriseEthernetQualification]:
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
    locId: str | Unset = UNSET,

) -> Response[Error | NbnEnterpriseEthernetQualification]:
    """ Enterprise Ethernet Site Qualification query

     Return information about the availability of Enterprise Ethernet services at a given NBN Location
    ID: nbn's own body, as Kinetix returns it and without a `result` wrapper.

    Args:
        loc_id (str | Unset):
        locId (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NbnEnterpriseEthernetQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> Error | NbnEnterpriseEthernetQualification | None:
    """ Enterprise Ethernet Site Qualification query

     Return information about the availability of Enterprise Ethernet services at a given NBN Location
    ID: nbn's own body, as Kinetix returns it and without a `result` wrapper.

    Args:
        loc_id (str | Unset):
        locId (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NbnEnterpriseEthernetQualification
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
locId=locId,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> Response[Error | NbnEnterpriseEthernetQualification]:
    """ Enterprise Ethernet Site Qualification query

     Return information about the availability of Enterprise Ethernet services at a given NBN Location
    ID: nbn's own body, as Kinetix returns it and without a `result` wrapper.

    Args:
        loc_id (str | Unset):
        locId (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NbnEnterpriseEthernetQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> Error | NbnEnterpriseEthernetQualification | None:
    """ Enterprise Ethernet Site Qualification query

     Return information about the availability of Enterprise Ethernet services at a given NBN Location
    ID: nbn's own body, as Kinetix returns it and without a `result` wrapper.

    Args:
        loc_id (str | Unset):
        locId (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NbnEnterpriseEthernetQualification
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
locId=locId,

    )).parsed
