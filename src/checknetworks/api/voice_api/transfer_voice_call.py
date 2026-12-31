from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.transfer_voice_call_body import TransferVoiceCallBody
from ...models.transfer_voice_call_response_202 import TransferVoiceCallResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    call_id: str,
    *,
    body: TransferVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/voice/calls/{call_id}/actions/transfer".format(call_id=quote(str(call_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | TransferVoiceCallResponse202 | None:
    if response.status_code == 202:
        response_202 = TransferVoiceCallResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | TransferVoiceCallResponse202]:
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
    body: TransferVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | TransferVoiceCallResponse202]:
    """ Transfer a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Calls another number and joins the caller to it. You are charged for the
    call out, as for a number you forward. A stream, playback or gather on the
    call ends first.

    `voice.call.transferred` says whether it connected. When it fails, your
    application holds the caller again. Once it has connected, the call ends
    when either side hangs up. A call you have bridged is a `409`.

    You may transfer to 000, 112 or 106. The call is then an emergency call
    and is never hung up. Overseas numbers need the application's
    `internationalCalls`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):
        body (TransferVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        call_id=call_id,
body=body,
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
    body: TransferVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | TransferVoiceCallResponse202 | None:
    """ Transfer a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Calls another number and joins the caller to it. You are charged for the
    call out, as for a number you forward. A stream, playback or gather on the
    call ends first.

    `voice.call.transferred` says whether it connected. When it fails, your
    application holds the caller again. Once it has connected, the call ends
    when either side hangs up. A call you have bridged is a `409`.

    You may transfer to 000, 112 or 106. The call is then an emergency call
    and is never hung up. Overseas numbers need the application's
    `internationalCalls`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):
        body (TransferVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TransferVoiceCallResponse202
     """


    return sync_detailed(
        call_id=call_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    call_id: str,
    *,
    client: AuthenticatedClient,
    body: TransferVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | TransferVoiceCallResponse202]:
    """ Transfer a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Calls another number and joins the caller to it. You are charged for the
    call out, as for a number you forward. A stream, playback or gather on the
    call ends first.

    `voice.call.transferred` says whether it connected. When it fails, your
    application holds the caller again. Once it has connected, the call ends
    when either side hangs up. A call you have bridged is a `409`.

    You may transfer to 000, 112 or 106. The call is then an emergency call
    and is never hung up. Overseas numbers need the application's
    `internationalCalls`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):
        body (TransferVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        call_id=call_id,
body=body,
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
    body: TransferVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | TransferVoiceCallResponse202 | None:
    """ Transfer a Call

     >**Required Scope(s):** voice:update

    Limit: 600 per minute for the key (call command).

    Calls another number and joins the caller to it. You are charged for the
    call out, as for a number you forward. A stream, playback or gather on the
    call ends first.

    `voice.call.transferred` says whether it connected. When it fails, your
    application holds the caller again. Once it has connected, the call ends
    when either side hangs up. A call you have bridged is a `409`.

    You may transfer to 000, 112 or 106. The call is then an emergency call
    and is never hung up. Overseas numbers need the application's
    `internationalCalls`.

    Args:
        call_id (str):
        idempotency_key (str | Unset):
        body (TransferVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TransferVoiceCallResponse202
     """


    return (await asyncio_detailed(
        call_id=call_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
