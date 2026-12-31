from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_vpn_users_response_200 import GetVpnUsersResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    external_ref: str | Unset = UNSET,
    group: UUID | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["externalRef"] = external_ref

    json_group: str | Unset = UNSET
    if not isinstance(group, Unset):
        json_group = str(group)
    params["group"] = json_group

    params["endUser"] = end_user

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/vpn/users",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetVpnUsersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetVpnUsersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetVpnUsersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    group: UUID | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetVpnUsersResponse200]:
    """ List VPN Users

     Your VPN users, by name. Removed users are not listed. Filter by
    `externalRef` for the user holding your own reference.

    Args:
        external_ref (str | Unset):
        group (UUID | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVpnUsersResponse200]
     """


    kwargs = _get_kwargs(
        external_ref=external_ref,
group=group,
end_user=end_user,
page=page,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    group: UUID | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetVpnUsersResponse200 | None:
    """ List VPN Users

     Your VPN users, by name. Removed users are not listed. Filter by
    `externalRef` for the user holding your own reference.

    Args:
        external_ref (str | Unset):
        group (UUID | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVpnUsersResponse200
     """


    return sync_detailed(
        client=client,
external_ref=external_ref,
group=group,
end_user=end_user,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    group: UUID | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetVpnUsersResponse200]:
    """ List VPN Users

     Your VPN users, by name. Removed users are not listed. Filter by
    `externalRef` for the user holding your own reference.

    Args:
        external_ref (str | Unset):
        group (UUID | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVpnUsersResponse200]
     """


    kwargs = _get_kwargs(
        external_ref=external_ref,
group=group,
end_user=end_user,
page=page,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    group: UUID | Unset = UNSET,
    end_user: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetVpnUsersResponse200 | None:
    """ List VPN Users

     Your VPN users, by name. Removed users are not listed. Filter by
    `externalRef` for the user holding your own reference.

    Args:
        external_ref (str | Unset):
        group (UUID | Unset):
        end_user (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVpnUsersResponse200
     """


    return (await asyncio_detailed(
        client=client,
external_ref=external_ref,
group=group,
end_user=end_user,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
