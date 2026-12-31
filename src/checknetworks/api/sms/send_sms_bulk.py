from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_sms_bulk_body import SendSmsBulkBody
from ...models.send_sms_bulk_response_202 import SendSmsBulkResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SendSmsBulkBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sms/bulk",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendSmsBulkResponse202 | None:
    if response.status_code == 202:
        response_202 = SendSmsBulkResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendSmsBulkResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendSmsBulkBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsBulkResponse202]:
    """ Send SMS to Many Numbers

     >**Required Scope(s):** sms:send

    Sends one message from one sender to up to 100 numbers. Each number gets
    its own message, sent and billed as `POST /sms` sends and bills it. Each
    has its own `messageId` to poll at `GET /sms/messages/{messageId}`.

    A number that is refused does not stop the others. Each number comes
    back in `messages`, in the order you listed it. It is either `pending`
    with its `messageId`, or `rejected` with the `error` that `POST /sms`
    would have answered for it:

    - `validation_failed` for a number that is not E.164, or a destination
      your account cannot send to. `reason` says why. Don't send it again
      unchanged.
    - `service_unavailable` when sending is paused on our side, or our SMS
      service could not take the message. Nothing was sent to that number.
      If no number was sent, retry later with the same `Idempotency-Key`:
      the answer is not stored against the key, so the retry sends once
      sending resumes. If any number was sent, send those numbers again
      later under a new key.

    A message we couldn't hand on at once is `pending`, as on `POST /sms`: we
    retry it for several hours, so don't send it again. A message the
    network refuses after we accepted it ends `failed`, with `sms.failed`.

    A number listed twice is sent once. The second is `rejected` as already
    listed. Once the cause is fixed, send the rejected numbers again under a
    new `Idempotency-Key`.

    The sender is the same for every number. An unapproved sender is refused
    as on `POST /sms`, with a `403` whose `code` is `sender_not_approved`.
    A sender of yours on the Do Not Carry List is refused with
    `sender_do_not_carry`. Nothing is sent.

    An account at its credit limit is refused the same way, with a `403`
    whose `code` is `credit_limit_reached`, and nothing is sent. If the
    account reaches its limit part way through, the numbers after that are
    `rejected` with `credit_limit_reached`. A suspended account is refused
    with `account_suspended`.

    A key limited to one end user sends only from that end user's own
    senders, as on `POST /sms`. Any other sender is the same `403`. Each
    message is recorded against the end user, so it counts on their bill.
    Your own key sending from one of an end user's senders records each
    message against that end user too, as on `POST /sms`.

    The call counts once against your rate limit, however many numbers it
    names.

    **A send is always idempotent.** Send an `Idempotency-Key`. A retry with
    the same key returns the original send's result instead of sending again.
    Without one, we make a key from the request and the current minute. The
    same request within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms),
    send to its test numbers, each with a fixed outcome.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsBulkResponse202]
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
    body: SendSmsBulkBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsBulkResponse202 | None:
    """ Send SMS to Many Numbers

     >**Required Scope(s):** sms:send

    Sends one message from one sender to up to 100 numbers. Each number gets
    its own message, sent and billed as `POST /sms` sends and bills it. Each
    has its own `messageId` to poll at `GET /sms/messages/{messageId}`.

    A number that is refused does not stop the others. Each number comes
    back in `messages`, in the order you listed it. It is either `pending`
    with its `messageId`, or `rejected` with the `error` that `POST /sms`
    would have answered for it:

    - `validation_failed` for a number that is not E.164, or a destination
      your account cannot send to. `reason` says why. Don't send it again
      unchanged.
    - `service_unavailable` when sending is paused on our side, or our SMS
      service could not take the message. Nothing was sent to that number.
      If no number was sent, retry later with the same `Idempotency-Key`:
      the answer is not stored against the key, so the retry sends once
      sending resumes. If any number was sent, send those numbers again
      later under a new key.

    A message we couldn't hand on at once is `pending`, as on `POST /sms`: we
    retry it for several hours, so don't send it again. A message the
    network refuses after we accepted it ends `failed`, with `sms.failed`.

    A number listed twice is sent once. The second is `rejected` as already
    listed. Once the cause is fixed, send the rejected numbers again under a
    new `Idempotency-Key`.

    The sender is the same for every number. An unapproved sender is refused
    as on `POST /sms`, with a `403` whose `code` is `sender_not_approved`.
    A sender of yours on the Do Not Carry List is refused with
    `sender_do_not_carry`. Nothing is sent.

    An account at its credit limit is refused the same way, with a `403`
    whose `code` is `credit_limit_reached`, and nothing is sent. If the
    account reaches its limit part way through, the numbers after that are
    `rejected` with `credit_limit_reached`. A suspended account is refused
    with `account_suspended`.

    A key limited to one end user sends only from that end user's own
    senders, as on `POST /sms`. Any other sender is the same `403`. Each
    message is recorded against the end user, so it counts on their bill.
    Your own key sending from one of an end user's senders records each
    message against that end user too, as on `POST /sms`.

    The call counts once against your rate limit, however many numbers it
    names.

    **A send is always idempotent.** Send an `Idempotency-Key`. A retry with
    the same key returns the original send's result instead of sending again.
    Without one, we make a key from the request and the current minute. The
    same request within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms),
    send to its test numbers, each with a fixed outcome.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsBulkResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendSmsBulkBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendSmsBulkResponse202]:
    """ Send SMS to Many Numbers

     >**Required Scope(s):** sms:send

    Sends one message from one sender to up to 100 numbers. Each number gets
    its own message, sent and billed as `POST /sms` sends and bills it. Each
    has its own `messageId` to poll at `GET /sms/messages/{messageId}`.

    A number that is refused does not stop the others. Each number comes
    back in `messages`, in the order you listed it. It is either `pending`
    with its `messageId`, or `rejected` with the `error` that `POST /sms`
    would have answered for it:

    - `validation_failed` for a number that is not E.164, or a destination
      your account cannot send to. `reason` says why. Don't send it again
      unchanged.
    - `service_unavailable` when sending is paused on our side, or our SMS
      service could not take the message. Nothing was sent to that number.
      If no number was sent, retry later with the same `Idempotency-Key`:
      the answer is not stored against the key, so the retry sends once
      sending resumes. If any number was sent, send those numbers again
      later under a new key.

    A message we couldn't hand on at once is `pending`, as on `POST /sms`: we
    retry it for several hours, so don't send it again. A message the
    network refuses after we accepted it ends `failed`, with `sms.failed`.

    A number listed twice is sent once. The second is `rejected` as already
    listed. Once the cause is fixed, send the rejected numbers again under a
    new `Idempotency-Key`.

    The sender is the same for every number. An unapproved sender is refused
    as on `POST /sms`, with a `403` whose `code` is `sender_not_approved`.
    A sender of yours on the Do Not Carry List is refused with
    `sender_do_not_carry`. Nothing is sent.

    An account at its credit limit is refused the same way, with a `403`
    whose `code` is `credit_limit_reached`, and nothing is sent. If the
    account reaches its limit part way through, the numbers after that are
    `rejected` with `credit_limit_reached`. A suspended account is refused
    with `account_suspended`.

    A key limited to one end user sends only from that end user's own
    senders, as on `POST /sms`. Any other sender is the same `403`. Each
    message is recorded against the end user, so it counts on their bill.
    Your own key sending from one of an end user's senders records each
    message against that end user too, as on `POST /sms`.

    The call counts once against your rate limit, however many numbers it
    names.

    **A send is always idempotent.** Send an `Idempotency-Key`. A retry with
    the same key returns the original send's result instead of sending again.
    Without one, we make a key from the request and the current minute. The
    same request within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms),
    send to its test numbers, each with a fixed outcome.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendSmsBulkResponse202]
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
    body: SendSmsBulkBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendSmsBulkResponse202 | None:
    """ Send SMS to Many Numbers

     >**Required Scope(s):** sms:send

    Sends one message from one sender to up to 100 numbers. Each number gets
    its own message, sent and billed as `POST /sms` sends and bills it. Each
    has its own `messageId` to poll at `GET /sms/messages/{messageId}`.

    A number that is refused does not stop the others. Each number comes
    back in `messages`, in the order you listed it. It is either `pending`
    with its `messageId`, or `rejected` with the `error` that `POST /sms`
    would have answered for it:

    - `validation_failed` for a number that is not E.164, or a destination
      your account cannot send to. `reason` says why. Don't send it again
      unchanged.
    - `service_unavailable` when sending is paused on our side, or our SMS
      service could not take the message. Nothing was sent to that number.
      If no number was sent, retry later with the same `Idempotency-Key`:
      the answer is not stored against the key, so the retry sends once
      sending resumes. If any number was sent, send those numbers again
      later under a new key.

    A message we couldn't hand on at once is `pending`, as on `POST /sms`: we
    retry it for several hours, so don't send it again. A message the
    network refuses after we accepted it ends `failed`, with `sms.failed`.

    A number listed twice is sent once. The second is `rejected` as already
    listed. Once the cause is fixed, send the rejected numbers again under a
    new `Idempotency-Key`.

    The sender is the same for every number. An unapproved sender is refused
    as on `POST /sms`, with a `403` whose `code` is `sender_not_approved`.
    A sender of yours on the Do Not Carry List is refused with
    `sender_do_not_carry`. Nothing is sent.

    An account at its credit limit is refused the same way, with a `403`
    whose `code` is `credit_limit_reached`, and nothing is sent. If the
    account reaches its limit part way through, the numbers after that are
    `rejected` with `credit_limit_reached`. A suspended account is refused
    with `account_suspended`.

    A key limited to one end user sends only from that end user's own
    senders, as on `POST /sms`. Any other sender is the same `403`. Each
    message is recorded against the end user, so it counts on their bill.
    Your own key sending from one of an end user's senders records each
    message against that end user too, as on `POST /sms`.

    The call counts once against your rate limit, however many numbers it
    names.

    **A send is always idempotent.** Send an `Idempotency-Key`. A retry with
    the same key returns the original send's result instead of sending again.
    Without one, we make a key from the request and the current minute. The
    same request within that minute is sent once.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#sms),
    send to its test numbers, each with a fixed outcome.

    Args:
        idempotency_key (str | Unset):
        body (SendSmsBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendSmsBulkResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
