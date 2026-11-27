from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_voice_sessions_response_200 import GetVoiceSessionsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/sessions",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetVoiceSessionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetVoiceSessionsResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetVoiceSessionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetVoiceSessionsResponse200]:
    """ Get Active Call Sessions

     >**Required Scope(s):** voice:read

    Returns the current number of active call sessions on your account. This is useful for real-time
    capacity monitoring and integrations that need to track concurrent call usage.

    The count is the calls the platform is rating on your account right now, across every trunk. If the
    count cannot be read the endpoint returns `503` rather than a misleading `0`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVoiceSessionsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GetVoiceSessionsResponse200 | None:
    """ Get Active Call Sessions

     >**Required Scope(s):** voice:read

    Returns the current number of active call sessions on your account. This is useful for real-time
    capacity monitoring and integrations that need to track concurrent call usage.

    The count is the calls the platform is rating on your account right now, across every trunk. If the
    count cannot be read the endpoint returns `503` rather than a misleading `0`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVoiceSessionsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetVoiceSessionsResponse200]:
    """ Get Active Call Sessions

     >**Required Scope(s):** voice:read

    Returns the current number of active call sessions on your account. This is useful for real-time
    capacity monitoring and integrations that need to track concurrent call usage.

    The count is the calls the platform is rating on your account right now, across every trunk. If the
    count cannot be read the endpoint returns `503` rather than a misleading `0`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetVoiceSessionsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GetVoiceSessionsResponse200 | None:
    """ Get Active Call Sessions

     >**Required Scope(s):** voice:read

    Returns the current number of active call sessions on your account. This is useful for real-time
    capacity monitoring and integrations that need to track concurrent call usage.

    The count is the calls the platform is rating on your account right now, across every trunk. If the
    count cannot be read the endpoint returns `503` rather than a misleading `0`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetVoiceSessionsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
