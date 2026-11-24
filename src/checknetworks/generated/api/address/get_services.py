from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_services_response_200 import GetServicesResponse200
from typing import cast



def _get_kwargs(
    loc_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/address/{loc_id}/services".format(loc_id=quote(str(loc_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetServicesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetServicesResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetServicesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetServicesResponse200]:
    """ List the known services that you have active at this location

     >**Required Scope(s):** data:read

    Lists your account's own NBN services provisioned at this location
    (keyed by the NBN LOC id). Services at this location managed by other
    providers are not listed. A location you hold no service at returns an
    empty list.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetServicesResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetServicesResponse200 | None:
    """ List the known services that you have active at this location

     >**Required Scope(s):** data:read

    Lists your account's own NBN services provisioned at this location
    (keyed by the NBN LOC id). Services at this location managed by other
    providers are not listed. A location you hold no service at returns an
    empty list.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetServicesResponse200
     """


    return sync_detailed(
        loc_id=loc_id,
client=client,

    ).parsed

async def asyncio_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetServicesResponse200]:
    """ List the known services that you have active at this location

     >**Required Scope(s):** data:read

    Lists your account's own NBN services provisioned at this location
    (keyed by the NBN LOC id). Services at this location managed by other
    providers are not listed. A location you hold no service at returns an
    empty list.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetServicesResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetServicesResponse200 | None:
    """ List the known services that you have active at this location

     >**Required Scope(s):** data:read

    Lists your account's own NBN services provisioned at this location
    (keyed by the NBN LOC id). Services at this location managed by other
    providers are not listed. A location you hold no service at returns an
    empty list.

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetServicesResponse200
     """


    return (await asyncio_detailed(
        loc_id=loc_id,
client=client,

    )).parsed
