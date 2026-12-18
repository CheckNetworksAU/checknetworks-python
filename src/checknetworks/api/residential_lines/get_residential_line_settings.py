from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_residential_line_settings_response_200 import GetResidentialLineSettingsResponse200
from typing import cast



def _get_kwargs(
    username: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/residential-lines/{username}/settings".format(username=quote(str(username), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetResidentialLineSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetResidentialLineSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetResidentialLineSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetResidentialLineSettingsResponse200]:
    """ Get a Residential Line's Call Settings

     >**Required Scope(s):** voice:read

    Returns the line's call forwarding, Do Not Disturb, anonymous call
    reject and call waiting, and the kinds of number it may call. It also
    returns the line's calling limits and any hold on its calls: its
    international call limit and hold, the countries it may call, and its
    daily spend cap with today's spend.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineSettingsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetResidentialLineSettingsResponse200 | None:
    """ Get a Residential Line's Call Settings

     >**Required Scope(s):** voice:read

    Returns the line's call forwarding, Do Not Disturb, anonymous call
    reject and call waiting, and the kinds of number it may call. It also
    returns the line's calling limits and any hold on its calls: its
    international call limit and hold, the countries it may call, and its
    daily spend cap with today's spend.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineSettingsResponse200
     """


    return sync_detailed(
        username=username,
client=client,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetResidentialLineSettingsResponse200]:
    """ Get a Residential Line's Call Settings

     >**Required Scope(s):** voice:read

    Returns the line's call forwarding, Do Not Disturb, anonymous call
    reject and call waiting, and the kinds of number it may call. It also
    returns the line's calling limits and any hold on its calls: its
    international call limit and hold, the countries it may call, and its
    daily spend cap with today's spend.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineSettingsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetResidentialLineSettingsResponse200 | None:
    """ Get a Residential Line's Call Settings

     >**Required Scope(s):** voice:read

    Returns the line's call forwarding, Do Not Disturb, anonymous call
    reject and call waiting, and the kinds of number it may call. It also
    returns the line's calling limits and any hold on its calls: its
    international call limit and hold, the countries it may call, and its
    daily spend cap with today's spend.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineSettingsResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,

    )).parsed
