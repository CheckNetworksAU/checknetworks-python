from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_router_passwords_response_200 import GetDataServiceRouterPasswordsResponse200
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/router/passwords".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceRouterPasswordsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceRouterPasswordsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceRouterPasswordsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceRouterPasswordsResponse200]:
    """ Retrieve a Managed Router's Passwords

     Returns the service's Wi-Fi password, and the management password a PPPoE
    router's TR-069 settings need.

    These are secrets, so this call needs the `data:credentials` scope. A
    `data:read` key gets `403`. We record every read against the service.
    `404` means the service has no managed router.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceRouterPasswordsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceRouterPasswordsResponse200 | None:
    """ Retrieve a Managed Router's Passwords

     Returns the service's Wi-Fi password, and the management password a PPPoE
    router's TR-069 settings need.

    These are secrets, so this call needs the `data:credentials` scope. A
    `data:read` key gets `403`. We record every read against the service.
    `404` means the service has no managed router.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceRouterPasswordsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceRouterPasswordsResponse200]:
    """ Retrieve a Managed Router's Passwords

     Returns the service's Wi-Fi password, and the management password a PPPoE
    router's TR-069 settings need.

    These are secrets, so this call needs the `data:credentials` scope. A
    `data:read` key gets `403`. We record every read against the service.
    `404` means the service has no managed router.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceRouterPasswordsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceRouterPasswordsResponse200 | None:
    """ Retrieve a Managed Router's Passwords

     Returns the service's Wi-Fi password, and the management password a PPPoE
    router's TR-069 settings need.

    These are secrets, so this call needs the `data:credentials` scope. A
    `data:read` key gets `403`. We record every read against the service.
    `404` means the service has no managed router.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceRouterPasswordsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
