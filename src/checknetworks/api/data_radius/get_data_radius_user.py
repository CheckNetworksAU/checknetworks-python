from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_radius_user_response_200 import GetDataRadiusUserResponse200
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/radius/{ref}".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetDataRadiusUserResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataRadiusUserResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetDataRadiusUserResponse200]:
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

) -> Response[Error | GetDataRadiusUserResponse200]:
    """ Retrieve a RADIUS User

     One RADIUS user.

    Address it by its own reference, or by any reference you already hold for
    the service — the order id, the product reference, or the service id.
    There is one user per service, so all of them resolve to the same record.

    The record carries the RADIUS detail: whether the address is static, the
    CGNAT public address and ports, IPv6, the last authentication and recent
    dropouts. For a service on Kinetix's RADIUS it is read live from Kinetix
    on each request; if Kinetix does not answer, `detailAvailable` is false
    and the detail fields are null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserResponse200]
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

) -> Error | GetDataRadiusUserResponse200 | None:
    """ Retrieve a RADIUS User

     One RADIUS user.

    Address it by its own reference, or by any reference you already hold for
    the service — the order id, the product reference, or the service id.
    There is one user per service, so all of them resolve to the same record.

    The record carries the RADIUS detail: whether the address is static, the
    CGNAT public address and ports, IPv6, the last authentication and recent
    dropouts. For a service on Kinetix's RADIUS it is read live from Kinetix
    on each request; if Kinetix does not answer, `detailAvailable` is false
    and the detail fields are null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataRadiusUserResponse200]:
    """ Retrieve a RADIUS User

     One RADIUS user.

    Address it by its own reference, or by any reference you already hold for
    the service — the order id, the product reference, or the service id.
    There is one user per service, so all of them resolve to the same record.

    The record carries the RADIUS detail: whether the address is static, the
    CGNAT public address and ports, IPv6, the last authentication and recent
    dropouts. For a service on Kinetix's RADIUS it is read live from Kinetix
    on each request; if Kinetix does not answer, `detailAvailable` is false
    and the detail fields are null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUserResponse200]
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

) -> Error | GetDataRadiusUserResponse200 | None:
    """ Retrieve a RADIUS User

     One RADIUS user.

    Address it by its own reference, or by any reference you already hold for
    the service — the order id, the product reference, or the service id.
    There is one user per service, so all of them resolve to the same record.

    The record carries the RADIUS detail: whether the address is static, the
    CGNAT public address and ports, IPv6, the last authentication and recent
    dropouts. For a service on Kinetix's RADIUS it is read live from Kinetix
    on each request; if Kinetix does not answer, `detailAvailable` is false
    and the detail fields are null.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUserResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
