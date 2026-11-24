from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_portal_logo_variant import check_get_end_user_portal_logo_variant
from ...models.get_end_user_portal_logo_variant import GetEndUserPortalLogoVariant
from typing import cast



def _get_kwargs(
    variant: GetEndUserPortalLogoVariant,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-user-portal/logos/{variant}".format(variant=quote(str(variant), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | None:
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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    variant: GetEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,

) -> Response[Error]:
    """ Download End-User Portal Logo

     >**Required Scope(s):** account:read

    The stored logo image. 404 when none is set.

    Args:
        variant (GetEndUserPortalLogoVariant):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
     """


    kwargs = _get_kwargs(
        variant=variant,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    variant: GetEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,

) -> Error | None:
    """ Download End-User Portal Logo

     >**Required Scope(s):** account:read

    The stored logo image. 404 when none is set.

    Args:
        variant (GetEndUserPortalLogoVariant):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
     """


    return sync_detailed(
        variant=variant,
client=client,

    ).parsed

async def asyncio_detailed(
    variant: GetEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,

) -> Response[Error]:
    """ Download End-User Portal Logo

     >**Required Scope(s):** account:read

    The stored logo image. 404 when none is set.

    Args:
        variant (GetEndUserPortalLogoVariant):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
     """


    kwargs = _get_kwargs(
        variant=variant,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    variant: GetEndUserPortalLogoVariant,
    *,
    client: AuthenticatedClient,

) -> Error | None:
    """ Download End-User Portal Logo

     >**Required Scope(s):** account:read

    The stored logo image. 404 when none is set.

    Args:
        variant (GetEndUserPortalLogoVariant):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
     """


    return (await asyncio_detailed(
        variant=variant,
client=client,

    )).parsed
