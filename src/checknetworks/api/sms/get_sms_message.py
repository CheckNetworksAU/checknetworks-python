from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_sms_message_response_200 import GetSmsMessageResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    message_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sms/messages/{message_id}".format(message_id=quote(str(message_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetSmsMessageResponse200 | None:
    if response.status_code == 200:
        response_200 = GetSmsMessageResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetSmsMessageResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    message_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetSmsMessageResponse200]:
    """ Get SMS Message

     >**Required Scope(s):** sms:read

    Returns one message on your account, with its `status`. The `Location`
    header of `POST /sms` points here. Send, then poll this until the message
    is `delivered` or `failed`. A message held for review reads `pending`
    with a `statusReason` until it is released or blocked.

    A message on another account answers `404`. So does an inbound message
    held as a suspected scam, which you never received. We audit reads with
    the message id, never the text.

    A key limited to one end user reads only that end user's messages. Your
    own and your other end users' messages answer `404`, as a missing one does.

    Args:
        message_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetSmsMessageResponse200]
     """


    kwargs = _get_kwargs(
        message_id=message_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    message_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetSmsMessageResponse200 | None:
    """ Get SMS Message

     >**Required Scope(s):** sms:read

    Returns one message on your account, with its `status`. The `Location`
    header of `POST /sms` points here. Send, then poll this until the message
    is `delivered` or `failed`. A message held for review reads `pending`
    with a `statusReason` until it is released or blocked.

    A message on another account answers `404`. So does an inbound message
    held as a suspected scam, which you never received. We audit reads with
    the message id, never the text.

    A key limited to one end user reads only that end user's messages. Your
    own and your other end users' messages answer `404`, as a missing one does.

    Args:
        message_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetSmsMessageResponse200
     """


    return sync_detailed(
        message_id=message_id,
client=client,

    ).parsed

async def asyncio_detailed(
    message_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetSmsMessageResponse200]:
    """ Get SMS Message

     >**Required Scope(s):** sms:read

    Returns one message on your account, with its `status`. The `Location`
    header of `POST /sms` points here. Send, then poll this until the message
    is `delivered` or `failed`. A message held for review reads `pending`
    with a `statusReason` until it is released or blocked.

    A message on another account answers `404`. So does an inbound message
    held as a suspected scam, which you never received. We audit reads with
    the message id, never the text.

    A key limited to one end user reads only that end user's messages. Your
    own and your other end users' messages answer `404`, as a missing one does.

    Args:
        message_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetSmsMessageResponse200]
     """


    kwargs = _get_kwargs(
        message_id=message_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    message_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetSmsMessageResponse200 | None:
    """ Get SMS Message

     >**Required Scope(s):** sms:read

    Returns one message on your account, with its `status`. The `Location`
    header of `POST /sms` points here. Send, then poll this until the message
    is `delivered` or `failed`. A message held for review reads `pending`
    with a `statusReason` until it is released or blocked.

    A message on another account answers `404`. So does an inbound message
    held as a suspected scam, which you never received. We audit reads with
    the message id, never the text.

    A key limited to one end user reads only that end user's messages. Your
    own and your other end users' messages answer `404`, as a missing one does.

    Args:
        message_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetSmsMessageResponse200
     """


    return (await asyncio_detailed(
        message_id=message_id,
client=client,

    )).parsed
