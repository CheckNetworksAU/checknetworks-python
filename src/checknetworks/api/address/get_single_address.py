from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.geographic_address import GeographicAddress
from typing import cast



def _get_kwargs(
    loc_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/address/{loc_id}".format(loc_id=quote(str(loc_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GeographicAddress | None:
    if response.status_code == 200:
        response_200 = GeographicAddress.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GeographicAddress]:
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

) -> Response[Error | GeographicAddress]:
    """ Get the address details for a nbn™ Location ID (LOC #)

     >**Required Scope(s):** data:read

    Returns the address body in nbn's own shape, without a `result` wrapper.

    To try calls without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of
    your account's [test addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeographicAddress]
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

) -> Error | GeographicAddress | None:
    """ Get the address details for a nbn™ Location ID (LOC #)

     >**Required Scope(s):** data:read

    Returns the address body in nbn's own shape, without a `result` wrapper.

    To try calls without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of
    your account's [test addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeographicAddress
     """


    return sync_detailed(
        loc_id=loc_id,
client=client,

    ).parsed

async def asyncio_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GeographicAddress]:
    """ Get the address details for a nbn™ Location ID (LOC #)

     >**Required Scope(s):** data:read

    Returns the address body in nbn's own shape, without a `result` wrapper.

    To try calls without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of
    your account's [test addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GeographicAddress]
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

) -> Error | GeographicAddress | None:
    """ Get the address details for a nbn™ Location ID (LOC #)

     >**Required Scope(s):** data:read

    Returns the address body in nbn's own shape, without a `result` wrapper.

    To try calls without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of
    your account's [test addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GeographicAddress
     """


    return (await asyncio_detailed(
        loc_id=loc_id,
client=client,

    )).parsed
