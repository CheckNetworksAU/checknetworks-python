from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.request_sms_sender_body import RequestSmsSenderBody
from ...models.request_sms_sender_response_201 import RequestSmsSenderResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: RequestSmsSenderBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms/senders",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RequestSmsSenderResponse201 | None:
    if response.status_code == 201:
        response_201 = RequestSmsSenderResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RequestSmsSenderResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RequestSmsSenderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestSmsSenderResponse201]:
    """ Request an SMS Sender

     >**Required Scope(s):** sms-senders:create

    Asks for a sender that `POST /sms` refused with `sender_not_approved`. The
    sender is a number you control, such as one ported elsewhere, or a sender
    ID of 3 to 11 letters and digits. A sender ID lands as `pending`. You can
    use it once our team approves it. Sending again for your own undecided or
    rejected request updates it.

    A number you do not hold with us lands as `awaiting_code`, and we text it
    a 6-digit code. Enter the code with `POST /sms/senders/{id}/verify` within
    30 minutes, and the request becomes `pending`. Our team does not see it
    before then. `codeExpiresAt` is null when the code could not be sent: send
    another with `POST /sms/senders/{id}/verification-code`. Asking again
    while a code is active sends no other. A number that was declined,
    withdrawn or revoked needs a new code.

    The call answers `422` when the sender is malformed, already approved, or
    held by one of your end users.

    Name one of your end users in `endUser` to ask for the sender for them.
    A key limited to one end user asks for the sender as that end user, as
    their portal does, and may name only itself. Our team approves it as any
    other request. Once approved, that end user's keys may send from it.

    `externalRef` and `metadata` are yours to set. A reference another of
    your sender requests holds is a 422, and nothing is requested. Asking
    again for the same sender replaces them with what you send, and a field
    you leave out is kept. Withdrawing a request frees its reference.

    When our team decides the request, `sms.senderApproved` or
    `sms.senderDeclined` is sent, the decline with the reason. A sender our
    team later revokes, blocks or unblocks sends `sms.senderRevoked`,
    `sms.senderBlocked` or `sms.senderUnblocked`.

    Args:
        idempotency_key (str | Unset):
        body (RequestSmsSenderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestSmsSenderResponse201]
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
    body: RequestSmsSenderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestSmsSenderResponse201 | None:
    """ Request an SMS Sender

     >**Required Scope(s):** sms-senders:create

    Asks for a sender that `POST /sms` refused with `sender_not_approved`. The
    sender is a number you control, such as one ported elsewhere, or a sender
    ID of 3 to 11 letters and digits. A sender ID lands as `pending`. You can
    use it once our team approves it. Sending again for your own undecided or
    rejected request updates it.

    A number you do not hold with us lands as `awaiting_code`, and we text it
    a 6-digit code. Enter the code with `POST /sms/senders/{id}/verify` within
    30 minutes, and the request becomes `pending`. Our team does not see it
    before then. `codeExpiresAt` is null when the code could not be sent: send
    another with `POST /sms/senders/{id}/verification-code`. Asking again
    while a code is active sends no other. A number that was declined,
    withdrawn or revoked needs a new code.

    The call answers `422` when the sender is malformed, already approved, or
    held by one of your end users.

    Name one of your end users in `endUser` to ask for the sender for them.
    A key limited to one end user asks for the sender as that end user, as
    their portal does, and may name only itself. Our team approves it as any
    other request. Once approved, that end user's keys may send from it.

    `externalRef` and `metadata` are yours to set. A reference another of
    your sender requests holds is a 422, and nothing is requested. Asking
    again for the same sender replaces them with what you send, and a field
    you leave out is kept. Withdrawing a request frees its reference.

    When our team decides the request, `sms.senderApproved` or
    `sms.senderDeclined` is sent, the decline with the reason. A sender our
    team later revokes, blocks or unblocks sends `sms.senderRevoked`,
    `sms.senderBlocked` or `sms.senderUnblocked`.

    Args:
        idempotency_key (str | Unset):
        body (RequestSmsSenderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestSmsSenderResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RequestSmsSenderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestSmsSenderResponse201]:
    """ Request an SMS Sender

     >**Required Scope(s):** sms-senders:create

    Asks for a sender that `POST /sms` refused with `sender_not_approved`. The
    sender is a number you control, such as one ported elsewhere, or a sender
    ID of 3 to 11 letters and digits. A sender ID lands as `pending`. You can
    use it once our team approves it. Sending again for your own undecided or
    rejected request updates it.

    A number you do not hold with us lands as `awaiting_code`, and we text it
    a 6-digit code. Enter the code with `POST /sms/senders/{id}/verify` within
    30 minutes, and the request becomes `pending`. Our team does not see it
    before then. `codeExpiresAt` is null when the code could not be sent: send
    another with `POST /sms/senders/{id}/verification-code`. Asking again
    while a code is active sends no other. A number that was declined,
    withdrawn or revoked needs a new code.

    The call answers `422` when the sender is malformed, already approved, or
    held by one of your end users.

    Name one of your end users in `endUser` to ask for the sender for them.
    A key limited to one end user asks for the sender as that end user, as
    their portal does, and may name only itself. Our team approves it as any
    other request. Once approved, that end user's keys may send from it.

    `externalRef` and `metadata` are yours to set. A reference another of
    your sender requests holds is a 422, and nothing is requested. Asking
    again for the same sender replaces them with what you send, and a field
    you leave out is kept. Withdrawing a request frees its reference.

    When our team decides the request, `sms.senderApproved` or
    `sms.senderDeclined` is sent, the decline with the reason. A sender our
    team later revokes, blocks or unblocks sends `sms.senderRevoked`,
    `sms.senderBlocked` or `sms.senderUnblocked`.

    Args:
        idempotency_key (str | Unset):
        body (RequestSmsSenderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestSmsSenderResponse201]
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
    body: RequestSmsSenderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestSmsSenderResponse201 | None:
    """ Request an SMS Sender

     >**Required Scope(s):** sms-senders:create

    Asks for a sender that `POST /sms` refused with `sender_not_approved`. The
    sender is a number you control, such as one ported elsewhere, or a sender
    ID of 3 to 11 letters and digits. A sender ID lands as `pending`. You can
    use it once our team approves it. Sending again for your own undecided or
    rejected request updates it.

    A number you do not hold with us lands as `awaiting_code`, and we text it
    a 6-digit code. Enter the code with `POST /sms/senders/{id}/verify` within
    30 minutes, and the request becomes `pending`. Our team does not see it
    before then. `codeExpiresAt` is null when the code could not be sent: send
    another with `POST /sms/senders/{id}/verification-code`. Asking again
    while a code is active sends no other. A number that was declined,
    withdrawn or revoked needs a new code.

    The call answers `422` when the sender is malformed, already approved, or
    held by one of your end users.

    Name one of your end users in `endUser` to ask for the sender for them.
    A key limited to one end user asks for the sender as that end user, as
    their portal does, and may name only itself. Our team approves it as any
    other request. Once approved, that end user's keys may send from it.

    `externalRef` and `metadata` are yours to set. A reference another of
    your sender requests holds is a 422, and nothing is requested. Asking
    again for the same sender replaces them with what you send, and a field
    you leave out is kept. Withdrawing a request frees its reference.

    When our team decides the request, `sms.senderApproved` or
    `sms.senderDeclined` is sent, the decline with the reason. A sender our
    team later revokes, blocks or unblocks sends `sms.senderRevoked`,
    `sms.senderBlocked` or `sms.senderUnblocked`.

    Args:
        idempotency_key (str | Unset):
        body (RequestSmsSenderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestSmsSenderResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
