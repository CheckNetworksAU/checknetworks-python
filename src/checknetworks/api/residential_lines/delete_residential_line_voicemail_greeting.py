from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_residential_line_voicemail_greeting_response_200 import DeleteResidentialLineVoicemailGreetingResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/residential-lines/{username}/voicemail/greeting".format(username=quote(str(username), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteResidentialLineVoicemailGreetingResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteResidentialLineVoicemailGreetingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteResidentialLineVoicemailGreetingResponse200 | Error]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteResidentialLineVoicemailGreetingResponse200 | Error]:
    """ Remove a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:update

    Removes the line's greeting, uploaded or recorded by phone, so callers
    hear the standard prompt. A line with no greeting is left as it is.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteResidentialLineVoicemailGreetingResponse200 | Error]
     """


    kwargs = _get_kwargs(
        username=username,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteResidentialLineVoicemailGreetingResponse200 | Error | None:
    """ Remove a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:update

    Removes the line's greeting, uploaded or recorded by phone, so callers
    hear the standard prompt. A line with no greeting is left as it is.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteResidentialLineVoicemailGreetingResponse200 | Error
     """


    return sync_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteResidentialLineVoicemailGreetingResponse200 | Error]:
    """ Remove a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:update

    Removes the line's greeting, uploaded or recorded by phone, so callers
    hear the standard prompt. A line with no greeting is left as it is.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteResidentialLineVoicemailGreetingResponse200 | Error]
     """


    kwargs = _get_kwargs(
        username=username,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteResidentialLineVoicemailGreetingResponse200 | Error | None:
    """ Remove a Residential Line's Voicemail Greeting

     >**Required Scope(s):** voice:update

    Removes the line's greeting, uploaded or recorded by phone, so callers
    hear the standard prompt. A line with no greeting is left as it is.

    Args:
        username (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteResidentialLineVoicemailGreetingResponse200 | Error
     """


    return (await asyncio_detailed(
        username=username,
client=client,
idempotency_key=idempotency_key,

    )).parsed
