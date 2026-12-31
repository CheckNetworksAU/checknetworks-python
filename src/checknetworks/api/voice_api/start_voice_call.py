from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.start_voice_call_body import StartVoiceCallBody
from ...models.start_voice_call_response_202 import StartVoiceCallResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: StartVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/voice/calls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | StartVoiceCallResponse202 | None:
    if response.status_code == 202:
        response_202 = StartVoiceCallResponse202.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | StartVoiceCallResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StartVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | StartVoiceCallResponse202]:
    """ Start a Call

     >**Required Scope(s):** voice:create

    Limit: 600 per minute for the key (call command).

    Calls a number from one of your Voice API applications. The `202` means
    we are placing the call, and gives its `callId`. The application then gets
    `voice.call.initiated`, and `voice.call.answered` when the person answers
    or `voice.call.hangup` when they do not. The call is charged as a call out
    from your account.

    **Off until you ask.** Calls the API starts are off for every account
    until Check Networks turns them on, once you have agreed to the terms for
    automated calls. Until then this answers `403`. Contact support.

    **Limits.** An account may start one call a second and 500 a day unless
    we have agreed otherwise. The day starts at midnight, Brisbane time. The
    application's `maxCalls` applies too. Over any of them this answers `429`
    with `Retry-After`, and nothing is placed.

    **Who you can call.** Never 000, 112 or 106: that is a `422` with the
    code `emergency_call`. Overseas numbers need the application's
    `internationalCalls`. A number your account may not call answers `403`,
    and `reason` says why.

    **Joining two calls.** `bridge` joins two calls on the same server only.
    Send the first call's id as `alongsideCallId` to place the new call
    beside it.

    An `applicationId` that is not one of yours is a `422`. A `503` can mean
    we lost touch while placing the call. Wait for its events before you
    start another.

    Args:
        idempotency_key (str | Unset):
        body (StartVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: StartVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | StartVoiceCallResponse202 | None:
    """ Start a Call

     >**Required Scope(s):** voice:create

    Limit: 600 per minute for the key (call command).

    Calls a number from one of your Voice API applications. The `202` means
    we are placing the call, and gives its `callId`. The application then gets
    `voice.call.initiated`, and `voice.call.answered` when the person answers
    or `voice.call.hangup` when they do not. The call is charged as a call out
    from your account.

    **Off until you ask.** Calls the API starts are off for every account
    until Check Networks turns them on, once you have agreed to the terms for
    automated calls. Until then this answers `403`. Contact support.

    **Limits.** An account may start one call a second and 500 a day unless
    we have agreed otherwise. The day starts at midnight, Brisbane time. The
    application's `maxCalls` applies too. Over any of them this answers `429`
    with `Retry-After`, and nothing is placed.

    **Who you can call.** Never 000, 112 or 106: that is a `422` with the
    code `emergency_call`. Overseas numbers need the application's
    `internationalCalls`. A number your account may not call answers `403`,
    and `reason` says why.

    **Joining two calls.** `bridge` joins two calls on the same server only.
    Send the first call's id as `alongsideCallId` to place the new call
    beside it.

    An `applicationId` that is not one of yours is a `422`. A `503` can mean
    we lost touch while placing the call. Wait for its events before you
    start another.

    Args:
        idempotency_key (str | Unset):
        body (StartVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartVoiceCallResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: StartVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | StartVoiceCallResponse202]:
    """ Start a Call

     >**Required Scope(s):** voice:create

    Limit: 600 per minute for the key (call command).

    Calls a number from one of your Voice API applications. The `202` means
    we are placing the call, and gives its `callId`. The application then gets
    `voice.call.initiated`, and `voice.call.answered` when the person answers
    or `voice.call.hangup` when they do not. The call is charged as a call out
    from your account.

    **Off until you ask.** Calls the API starts are off for every account
    until Check Networks turns them on, once you have agreed to the terms for
    automated calls. Until then this answers `403`. Contact support.

    **Limits.** An account may start one call a second and 500 a day unless
    we have agreed otherwise. The day starts at midnight, Brisbane time. The
    application's `maxCalls` applies too. Over any of them this answers `429`
    with `Retry-After`, and nothing is placed.

    **Who you can call.** Never 000, 112 or 106: that is a `422` with the
    code `emergency_call`. Overseas numbers need the application's
    `internationalCalls`. A number your account may not call answers `403`,
    and `reason` says why.

    **Joining two calls.** `bridge` joins two calls on the same server only.
    Send the first call's id as `alongsideCallId` to place the new call
    beside it.

    An `applicationId` that is not one of yours is a `422`. A `503` can mean
    we lost touch while placing the call. Wait for its events before you
    start another.

    Args:
        idempotency_key (str | Unset):
        body (StartVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartVoiceCallResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: StartVoiceCallBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | StartVoiceCallResponse202 | None:
    """ Start a Call

     >**Required Scope(s):** voice:create

    Limit: 600 per minute for the key (call command).

    Calls a number from one of your Voice API applications. The `202` means
    we are placing the call, and gives its `callId`. The application then gets
    `voice.call.initiated`, and `voice.call.answered` when the person answers
    or `voice.call.hangup` when they do not. The call is charged as a call out
    from your account.

    **Off until you ask.** Calls the API starts are off for every account
    until Check Networks turns them on, once you have agreed to the terms for
    automated calls. Until then this answers `403`. Contact support.

    **Limits.** An account may start one call a second and 500 a day unless
    we have agreed otherwise. The day starts at midnight, Brisbane time. The
    application's `maxCalls` applies too. Over any of them this answers `429`
    with `Retry-After`, and nothing is placed.

    **Who you can call.** Never 000, 112 or 106: that is a `422` with the
    code `emergency_call`. Overseas numbers need the application's
    `internationalCalls`. A number your account may not call answers `403`,
    and `reason` says why.

    **Joining two calls.** `bridge` joins two calls on the same server only.
    Send the first call's id as `alongsideCallId` to place the new call
    beside it.

    An `applicationId` that is not one of yours is a `422`. A `503` can mean
    we lost touch while placing the call. Wait for its events before you
    start another.

    Args:
        idempotency_key (str | Unset):
        body (StartVoiceCallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartVoiceCallResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
