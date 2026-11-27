from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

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
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SendSmsResponse202 | None:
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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SendSmsResponse202]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsResponse202]:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Send an SMS message from a sender on your account.

    The `from` sender must be either a DID on your account that has SMS enabled (check via `GET
    /numbers` — the `smsEnabled` field), or another sender approved for your account (a number ported
    for SMS, or an alphanumeric Sender ID). Request approval for any other sender with `POST
    /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is `sender_not_approved`.

    **A send is always idempotent.** At a flat rate-limit tier, a stuck client-side retry loop against
    an un-deduplicated send can bill and deliver the same message hundreds of times over. Send an
    `Idempotency-Key`, the mechanism in the Idempotency guide above, and a retry with the same key
    returns the original send's result instead of sending again. An integration that can't send the
    header may leave it out: a key is then made from the request and the current minute, so the same
    message from the same sender to the same number within that minute is sent once.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsResponse202]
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
    body: SendSmsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsResponse202 | None:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Send an SMS message from a sender on your account.

    The `from` sender must be either a DID on your account that has SMS enabled (check via `GET
    /numbers` — the `smsEnabled` field), or another sender approved for your account (a number ported
    for SMS, or an alphanumeric Sender ID). Request approval for any other sender with `POST
    /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is `sender_not_approved`.

    **A send is always idempotent.** At a flat rate-limit tier, a stuck client-side retry loop against
    an un-deduplicated send can bill and deliver the same message hundreds of times over. Send an
    `Idempotency-Key`, the mechanism in the Idempotency guide above, and a retry with the same key
    returns the original send's result instead of sending again. An integration that can't send the
    header may leave it out: a key is then made from the request and the current minute, so the same
    message from the same sender to the same number within that minute is sent once.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendSmsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsResponse202]:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Send an SMS message from a sender on your account.

    The `from` sender must be either a DID on your account that has SMS enabled (check via `GET
    /numbers` — the `smsEnabled` field), or another sender approved for your account (a number ported
    for SMS, or an alphanumeric Sender ID). Request approval for any other sender with `POST
    /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is `sender_not_approved`.

    **A send is always idempotent.** At a flat rate-limit tier, a stuck client-side retry loop against
    an un-deduplicated send can bill and deliver the same message hundreds of times over. Send an
    `Idempotency-Key`, the mechanism in the Idempotency guide above, and a retry with the same key
    returns the original send's result instead of sending again. An integration that can't send the
    header may leave it out: a key is then made from the request and the current minute, so the same
    message from the same sender to the same number within that minute is sent once.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsResponse202]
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
    body: SendSmsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsResponse202 | None:
    """ Send SMS

     >**Required Scope(s):** sms:send

    Send an SMS message from a sender on your account.

    The `from` sender must be either a DID on your account that has SMS enabled (check via `GET
    /numbers` — the `smsEnabled` field), or another sender approved for your account (a number ported
    for SMS, or an alphanumeric Sender ID). Request approval for any other sender with `POST
    /sms/senders`. An unapproved sender is rejected with a `403` whose `code` is `sender_not_approved`.

    **A send is always idempotent.** At a flat rate-limit tier, a stuck client-side retry loop against
    an un-deduplicated send can bill and deliver the same message hundreds of times over. Send an
    `Idempotency-Key`, the mechanism in the Idempotency guide above, and a retry with the same key
    returns the original send's result instead of sending again. An integration that can't send the
    header may leave it out: a key is then made from the request and the current minute, so the same
    message from the same sender to the same number within that minute is sent once.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
