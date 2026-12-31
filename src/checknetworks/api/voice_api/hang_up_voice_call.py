from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.hang_up_voice_call_response_202 import HangUpVoiceCallResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    call_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/voice/calls/{call_id}/actions/hangup".format(call_id=quote(str(call_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | HangUpVoiceCallResponse202 | None:
    if response.status_code == 202:
        response_202 = HangUpVoiceCallResponse202.from_dict(response.json())



        return response_202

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | HangUpVoiceCallResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    call_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HangUpVoiceCallResponse202]:
    """ Hang Up a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Ends a call one of your applications holds, answered or not.
    `voice.call.hangup` says it has ended.

    **An emergency call is never hung up.** Once you have transferred a call
    to 000, 112 or 106, this answers `422` with the code `emergency_call`.

    For a call on a SIP trunk, use `POST /voice/calls/{callId}/hangup`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HangUpVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        call_id=call_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    call_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | HangUpVoiceCallResponse202 | None:
    """ Hang Up a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Ends a call one of your applications holds, answered or not.
    `voice.call.hangup` says it has ended.

    **An emergency call is never hung up.** Once you have transferred a call
    to 000, 112 or 106, this answers `422` with the code `emergency_call`.

    For a call on a SIP trunk, use `POST /voice/calls/{callId}/hangup`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HangUpVoiceCallResponse202
     """


    return sync_detailed(
        call_id=call_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    call_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | HangUpVoiceCallResponse202]:
    """ Hang Up a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Ends a call one of your applications holds, answered or not.
    `voice.call.hangup` says it has ended.

    **An emergency call is never hung up.** Once you have transferred a call
    to 000, 112 or 106, this answers `422` with the code `emergency_call`.

    For a call on a SIP trunk, use `POST /voice/calls/{callId}/hangup`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HangUpVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        call_id=call_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    call_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | HangUpVoiceCallResponse202 | None:
    """ Hang Up a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Ends a call one of your applications holds, answered or not.
    `voice.call.hangup` says it has ended.

    **An emergency call is never hung up.** Once you have transferred a call
    to 000, 112 or 106, this answers `422` with the code `emergency_call`.

    For a call on a SIP trunk, use `POST /voice/calls/{callId}/hangup`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HangUpVoiceCallResponse202
     """


    return (await asyncio_detailed(
        call_id=call_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
