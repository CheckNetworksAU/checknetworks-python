from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_sms_body import SendSmsBody
from ...models.send_sms_response_202 import SendSmsResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SendSmsBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendSmsResponse202 | None:
    if response.status_code == 202:
        response_202 = SendSmsResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendSmsResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendSmsBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsResponse202]:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Sends an SMS message from a sender on your account.

    The `from` sender must be one of two things. It can be a DID on your account that has SMS enabled.
    Check the `smsEnabled` field on `GET /numbers`. Or it can be another sender approved for your
    account, which is a number ported for SMS or an alphanumeric Sender ID. Request approval for any
    other sender with `POST /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is
    `sender_not_approved`. A sender of yours on the Do Not Carry List is rejected with
    `sender_do_not_carry`.

    A key limited to one end user sends only from that end user's own senders. That is a mobile number
    they hold, or a sender they asked for and we approved. Any other sender is rejected with the same
    `403`. The message is recorded against the end user, so it counts on their bill.

    An account at its credit limit can't send. The send is rejected with a `403` whose `code` is
    `credit_limit_reached`, and nothing is sent or charged. A payment that brings the account back under
    its limit lifts it. A suspended account is rejected with `account_suspended`.

    A message your own key sends from one of an end user's senders is recorded against that end user
    too. It shows in their history, their webhook endpoints get its events, and it counts on their bill.
    One from your own sender is recorded against no end user.

    **A send is always idempotent.** A stuck retry loop in your client can bill and deliver the same
    message hundreds of times if the send is not de-duplicated. Send an `Idempotency-Key`, as the
    Idempotency guide above describes. A retry with the same key returns the original send's result
    instead of sending again. If your integration cannot send the header, you can leave it out. We then
    make a key from the request and the current minute. The same message from the same sender to the
    same number within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms), send to its test numbers,
    each with a fixed outcome.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SendSmsBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsResponse202 | None:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Sends an SMS message from a sender on your account.

    The `from` sender must be one of two things. It can be a DID on your account that has SMS enabled.
    Check the `smsEnabled` field on `GET /numbers`. Or it can be another sender approved for your
    account, which is a number ported for SMS or an alphanumeric Sender ID. Request approval for any
    other sender with `POST /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is
    `sender_not_approved`. A sender of yours on the Do Not Carry List is rejected with
    `sender_do_not_carry`.

    A key limited to one end user sends only from that end user's own senders. That is a mobile number
    they hold, or a sender they asked for and we approved. Any other sender is rejected with the same
    `403`. The message is recorded against the end user, so it counts on their bill.

    An account at its credit limit can't send. The send is rejected with a `403` whose `code` is
    `credit_limit_reached`, and nothing is sent or charged. A payment that brings the account back under
    its limit lifts it. A suspended account is rejected with `account_suspended`.

    A message your own key sends from one of an end user's senders is recorded against that end user
    too. It shows in their history, their webhook endpoints get its events, and it counts on their bill.
    One from your own sender is recorded against no end user.

    **A send is always idempotent.** A stuck retry loop in your client can bill and deliver the same
    message hundreds of times if the send is not de-duplicated. Send an `Idempotency-Key`, as the
    Idempotency guide above describes. A retry with the same key returns the original send's result
    instead of sending again. If your integration cannot send the header, you can leave it out. We then
    make a key from the request and the current minute. The same message from the same sender to the
    same number within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms), send to its test numbers,
    each with a fixed outcome.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsResponse202
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendSmsBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsResponse202]:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Sends an SMS message from a sender on your account.

    The `from` sender must be one of two things. It can be a DID on your account that has SMS enabled.
    Check the `smsEnabled` field on `GET /numbers`. Or it can be another sender approved for your
    account, which is a number ported for SMS or an alphanumeric Sender ID. Request approval for any
    other sender with `POST /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is
    `sender_not_approved`. A sender of yours on the Do Not Carry List is rejected with
    `sender_do_not_carry`.

    A key limited to one end user sends only from that end user's own senders. That is a mobile number
    they hold, or a sender they asked for and we approved. Any other sender is rejected with the same
    `403`. The message is recorded against the end user, so it counts on their bill.

    An account at its credit limit can't send. The send is rejected with a `403` whose `code` is
    `credit_limit_reached`, and nothing is sent or charged. A payment that brings the account back under
    its limit lifts it. A suspended account is rejected with `account_suspended`.

    A message your own key sends from one of an end user's senders is recorded against that end user
    too. It shows in their history, their webhook endpoints get its events, and it counts on their bill.
    One from your own sender is recorded against no end user.

    **A send is always idempotent.** A stuck retry loop in your client can bill and deliver the same
    message hundreds of times if the send is not de-duplicated. Send an `Idempotency-Key`, as the
    Idempotency guide above describes. A retry with the same key returns the original send's result
    instead of sending again. If your integration cannot send the header, you can leave it out. We then
    make a key from the request and the current minute. The same message from the same sender to the
    same number within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms), send to its test numbers,
    each with a fixed outcome.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SendSmsBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsResponse202 | None:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Sends an SMS message from a sender on your account.

    The `from` sender must be one of two things. It can be a DID on your account that has SMS enabled.
    Check the `smsEnabled` field on `GET /numbers`. Or it can be another sender approved for your
    account, which is a number ported for SMS or an alphanumeric Sender ID. Request approval for any
    other sender with `POST /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is
    `sender_not_approved`. A sender of yours on the Do Not Carry List is rejected with
    `sender_do_not_carry`.

    A key limited to one end user sends only from that end user's own senders. That is a mobile number
    they hold, or a sender they asked for and we approved. Any other sender is rejected with the same
    `403`. The message is recorded against the end user, so it counts on their bill.

    An account at its credit limit can't send. The send is rejected with a `403` whose `code` is
    `credit_limit_reached`, and nothing is sent or charged. A payment that brings the account back under
    its limit lifts it. A suspended account is rejected with `account_suspended`.

    A message your own key sends from one of an end user's senders is recorded against that end user
    too. It shows in their history, their webhook endpoints get its events, and it counts on their bill.
    One from your own sender is recorded against no end user.

    **A send is always idempotent.** A stuck retry loop in your client can bill and deliver the same
    message hundreds of times if the send is not de-duplicated. Send an `Idempotency-Key`, as the
    Idempotency guide above describes. A retry with the same key returns the original send's result
    instead of sending again. If your integration cannot send the header, you can leave it out. We then
    make a key from the request and the current minute. The same message from the same sender to the
    same number within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms), send to its test numbers,
    each with a fixed outcome.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
