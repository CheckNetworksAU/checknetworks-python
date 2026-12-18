from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_residential_line_voicemail_greeting_response_200 import GetResidentialLineVoicemailGreetingResponse200
from typing import cast



def _get_kwargs(
    username: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/residential-lines/{username}/voicemail/greeting".format(username=quote(str(username), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetResidentialLineVoicemailGreetingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetResidentialLineVoicemailGreetingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetResidentialLineVoicemailGreetingResponse200]:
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

) -> Response[Error | GetResidentialLineVoicemailGreetingResponse200]:
    """ Get a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:read

    Returns where the line's greeting came from: `upload` for one uploaded
    here or in a portal, `phone` for one the end user recorded from *97, or
    `null` when callers hear the standard prompt. Fetch the audio from
    `GET /residential-lines/{username}/voicemail/greeting/audio`.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineVoicemailGreetingResponse200]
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

) -> Error | GetResidentialLineVoicemailGreetingResponse200 | None:
    """ Get a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:read

    Returns where the line's greeting came from: `upload` for one uploaded
    here or in a portal, `phone` for one the end user recorded from *97, or
    `null` when callers hear the standard prompt. Fetch the audio from
    `GET /residential-lines/{username}/voicemail/greeting/audio`.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineVoicemailGreetingResponse200
     """


    return sync_detailed(
        username=username,
client=client,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetResidentialLineVoicemailGreetingResponse200]:
    """ Get a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:read

    Returns where the line's greeting came from: `upload` for one uploaded
    here or in a portal, `phone` for one the end user recorded from *97, or
    `null` when callers hear the standard prompt. Fetch the audio from
    `GET /residential-lines/{username}/voicemail/greeting/audio`.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineVoicemailGreetingResponse200]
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

) -> Error | GetResidentialLineVoicemailGreetingResponse200 | None:
    """ Get a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:read

    Returns where the line's greeting came from: `upload` for one uploaded
    here or in a portal, `phone` for one the end user recorded from *97, or
    `null` when callers hear the standard prompt. Fetch the audio from
    `GET /residential-lines/{username}/voicemail/greeting/audio`.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineVoicemailGreetingResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,

    )).parsed
