from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_vpn_user_profile_response_200 import GetVpnUserProfileResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/vpn/users/{id}/profile".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetVpnUserProfileResponse200 | None:
    if response.status_code == 200:
        response_200 = GetVpnUserProfileResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetVpnUserProfileResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetVpnUserProfileResponse200]:
    """ Get a VPN User's Profile

     A link to download the user's OpenVPN profile (`.ovpn`). The link works
    for 5 minutes. The profile holds the user's private key, so it needs its
    own scope, `vpn:credentials`, and we record each link we give.

    The call answers `409` while the profile is still being made
    (`profileReady` is false), or while the user is suspended.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVpnUserProfileResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetVpnUserProfileResponse200 | None:
    """ Get a VPN User's Profile

     A link to download the user's OpenVPN profile (`.ovpn`). The link works
    for 5 minutes. The profile holds the user's private key, so it needs its
    own scope, `vpn:credentials`, and we record each link we give.

    The call answers `409` while the profile is still being made
    (`profileReady` is false), or while the user is suspended.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVpnUserProfileResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetVpnUserProfileResponse200]:
    """ Get a VPN User's Profile

     A link to download the user's OpenVPN profile (`.ovpn`). The link works
    for 5 minutes. The profile holds the user's private key, so it needs its
    own scope, `vpn:credentials`, and we record each link we give.

    The call answers `409` while the profile is still being made
    (`profileReady` is false), or while the user is suspended.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVpnUserProfileResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetVpnUserProfileResponse200 | None:
    """ Get a VPN User's Profile

     A link to download the user's OpenVPN profile (`.ovpn`). The link works
    for 5 minutes. The profile holds the user's private key, so it needs its
    own scope, `vpn:credentials`, and we record each link we give.

    The call answers `409` while the profile is still being made
    (`profileReady` is false), or while the user is suspended.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVpnUserProfileResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
