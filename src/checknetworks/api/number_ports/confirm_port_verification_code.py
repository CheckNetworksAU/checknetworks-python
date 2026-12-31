from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.confirm_port_verification_code_body import ConfirmPortVerificationCodeBody
from ...models.confirm_port_verification_code_response_200 import ConfirmPortVerificationCodeResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    body: ConfirmPortVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/confirm".format(reference=quote(str(reference), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ConfirmPortVerificationCodeResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ConfirmPortVerificationCodeResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ConfirmPortVerificationCodeResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: ConfirmPortVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ConfirmPortVerificationCodeResponse200 | Error]:
    """ Confirm a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Confirms the six-digit code we sent the mobile number's holder, for a port
    in state `ppv_sent`. A correct code moves the port to `ppv_validated` and
    we lodge it with the carrier.

    Send it only while the holder is with you and has the phone that received
    the code, and say so with `holderPresent`. Without it the code is not
    checked and no attempt is used. If the holder is not with you, ask them to
    reply to the text with the code, which needs no call from you, or send
    them a link with `POST /ports/{reference}/delegations`.

    A refusal is a 422 on `code`. Its message says what to do. The code is
    wrong, and the message gives the attempts left. Or it has lapsed, and you
    send a fresh one with `POST /ports/{reference}/verification-code`. Or the
    port is not waiting for a code. Five wrong codes per port, counted across
    every code sent, reject the port. A 503 means we could not check the code
    just then, and the attempt was not counted.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ConfirmPortVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmPortVerificationCodeResponse200 | Error]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: ConfirmPortVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> ConfirmPortVerificationCodeResponse200 | Error | None:
    """ Confirm a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Confirms the six-digit code we sent the mobile number's holder, for a port
    in state `ppv_sent`. A correct code moves the port to `ppv_validated` and
    we lodge it with the carrier.

    Send it only while the holder is with you and has the phone that received
    the code, and say so with `holderPresent`. Without it the code is not
    checked and no attempt is used. If the holder is not with you, ask them to
    reply to the text with the code, which needs no call from you, or send
    them a link with `POST /ports/{reference}/delegations`.

    A refusal is a 422 on `code`. Its message says what to do. The code is
    wrong, and the message gives the attempts left. Or it has lapsed, and you
    send a fresh one with `POST /ports/{reference}/verification-code`. Or the
    port is not waiting for a code. Five wrong codes per port, counted across
    every code sent, reject the port. A 503 means we could not check the code
    just then, and the attempt was not counted.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ConfirmPortVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmPortVerificationCodeResponse200 | Error
     """


    return sync_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: ConfirmPortVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ConfirmPortVerificationCodeResponse200 | Error]:
    """ Confirm a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Confirms the six-digit code we sent the mobile number's holder, for a port
    in state `ppv_sent`. A correct code moves the port to `ppv_validated` and
    we lodge it with the carrier.

    Send it only while the holder is with you and has the phone that received
    the code, and say so with `holderPresent`. Without it the code is not
    checked and no attempt is used. If the holder is not with you, ask them to
    reply to the text with the code, which needs no call from you, or send
    them a link with `POST /ports/{reference}/delegations`.

    A refusal is a 422 on `code`. Its message says what to do. The code is
    wrong, and the message gives the attempts left. Or it has lapsed, and you
    send a fresh one with `POST /ports/{reference}/verification-code`. Or the
    port is not waiting for a code. Five wrong codes per port, counted across
    every code sent, reject the port. A 503 means we could not check the code
    just then, and the attempt was not counted.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ConfirmPortVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmPortVerificationCodeResponse200 | Error]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: ConfirmPortVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> ConfirmPortVerificationCodeResponse200 | Error | None:
    """ Confirm a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Confirms the six-digit code we sent the mobile number's holder, for a port
    in state `ppv_sent`. A correct code moves the port to `ppv_validated` and
    we lodge it with the carrier.

    Send it only while the holder is with you and has the phone that received
    the code, and say so with `holderPresent`. Without it the code is not
    checked and no attempt is used. If the holder is not with you, ask them to
    reply to the text with the code, which needs no call from you, or send
    them a link with `POST /ports/{reference}/delegations`.

    A refusal is a 422 on `code`. Its message says what to do. The code is
    wrong, and the message gives the attempts left. Or it has lapsed, and you
    send a fresh one with `POST /ports/{reference}/verification-code`. Or the
    port is not waiting for a code. Five wrong codes per port, counted across
    every code sent, reject the port. A 503 means we could not check the code
    just then, and the attempt was not counted.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ConfirmPortVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmPortVerificationCodeResponse200 | Error
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
