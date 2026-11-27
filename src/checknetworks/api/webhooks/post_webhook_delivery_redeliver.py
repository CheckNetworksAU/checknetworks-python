from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_webhook_delivery_redeliver_response_202 import PostWebhookDeliveryRedeliverResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{webhook_id}/deliveries/{delivery_id}/redeliver".format(webhook_id=quote(str(webhook_id), safe=""),delivery_id=quote(str(delivery_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostWebhookDeliveryRedeliverResponse202 | None:
    if response.status_code == 202:
        response_202 = PostWebhookDeliveryRedeliverResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostWebhookDeliveryRedeliverResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookDeliveryRedeliverResponse202]:
    """ Redeliver a Webhook Event

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends a past event to the endpoint again.

    The replay carries the **same `eventId`** as the original, so a handler
    that de-duplicates on `eventId` — as the webhooks guide recommends — sees
    the same event rather than a new one. It also carries the **original
    `occurredAt`** (when the event actually happened, not when it was
    replayed) but gets its own, later `sequence` number, since delivering it
    again is a new event in your endpoint's delivery order. It is recorded as
    a new delivery with its own id; the original is left untouched, so the
    history stays a faithful record of what happened.

    Any settled delivery may be replayed, including one that was delivered
    successfully — useful when your side acknowledged an event and then lost
    it. A delivery still `queued` cannot: its first attempt has not resolved
    yet, and a replay would race it (`409`).

    Redelivery is allowed even while the endpoint is currently disabled
    (auto-disabled after 20 consecutive failures) — that is precisely the
    state the dead letters you are trying to recover are stuck in, and making
    you re-enable the endpoint first would reset the failure count that is
    the evidence of what went wrong.

    A delivery is replayed once. Redelivering one that was already replayed
    sends the newest replay of that event again, and is refused with `409`
    while that replay is still `queued`. It is also refused with `409` while
    the endpoint holds 100 queued deliveries.

    Args:
        webhook_id (UUID):
        delivery_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookDeliveryRedeliverResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
delivery_id=delivery_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookDeliveryRedeliverResponse202 | None:
    """ Redeliver a Webhook Event

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends a past event to the endpoint again.

    The replay carries the **same `eventId`** as the original, so a handler
    that de-duplicates on `eventId` — as the webhooks guide recommends — sees
    the same event rather than a new one. It also carries the **original
    `occurredAt`** (when the event actually happened, not when it was
    replayed) but gets its own, later `sequence` number, since delivering it
    again is a new event in your endpoint's delivery order. It is recorded as
    a new delivery with its own id; the original is left untouched, so the
    history stays a faithful record of what happened.

    Any settled delivery may be replayed, including one that was delivered
    successfully — useful when your side acknowledged an event and then lost
    it. A delivery still `queued` cannot: its first attempt has not resolved
    yet, and a replay would race it (`409`).

    Redelivery is allowed even while the endpoint is currently disabled
    (auto-disabled after 20 consecutive failures) — that is precisely the
    state the dead letters you are trying to recover are stuck in, and making
    you re-enable the endpoint first would reset the failure count that is
    the evidence of what went wrong.

    A delivery is replayed once. Redelivering one that was already replayed
    sends the newest replay of that event again, and is refused with `409`
    while that replay is still `queued`. It is also refused with `409` while
    the endpoint holds 100 queued deliveries.

    Args:
        webhook_id (UUID):
        delivery_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookDeliveryRedeliverResponse202
     """


    return sync_detailed(
        webhook_id=webhook_id,
delivery_id=delivery_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookDeliveryRedeliverResponse202]:
    """ Redeliver a Webhook Event

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends a past event to the endpoint again.

    The replay carries the **same `eventId`** as the original, so a handler
    that de-duplicates on `eventId` — as the webhooks guide recommends — sees
    the same event rather than a new one. It also carries the **original
    `occurredAt`** (when the event actually happened, not when it was
    replayed) but gets its own, later `sequence` number, since delivering it
    again is a new event in your endpoint's delivery order. It is recorded as
    a new delivery with its own id; the original is left untouched, so the
    history stays a faithful record of what happened.

    Any settled delivery may be replayed, including one that was delivered
    successfully — useful when your side acknowledged an event and then lost
    it. A delivery still `queued` cannot: its first attempt has not resolved
    yet, and a replay would race it (`409`).

    Redelivery is allowed even while the endpoint is currently disabled
    (auto-disabled after 20 consecutive failures) — that is precisely the
    state the dead letters you are trying to recover are stuck in, and making
    you re-enable the endpoint first would reset the failure count that is
    the evidence of what went wrong.

    A delivery is replayed once. Redelivering one that was already replayed
    sends the newest replay of that event again, and is refused with `409`
    while that replay is still `queued`. It is also refused with `409` while
    the endpoint holds 100 queued deliveries.

    Args:
        webhook_id (UUID):
        delivery_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookDeliveryRedeliverResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
delivery_id=delivery_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookDeliveryRedeliverResponse202 | None:
    """ Redeliver a Webhook Event

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends a past event to the endpoint again.

    The replay carries the **same `eventId`** as the original, so a handler
    that de-duplicates on `eventId` — as the webhooks guide recommends — sees
    the same event rather than a new one. It also carries the **original
    `occurredAt`** (when the event actually happened, not when it was
    replayed) but gets its own, later `sequence` number, since delivering it
    again is a new event in your endpoint's delivery order. It is recorded as
    a new delivery with its own id; the original is left untouched, so the
    history stays a faithful record of what happened.

    Any settled delivery may be replayed, including one that was delivered
    successfully — useful when your side acknowledged an event and then lost
    it. A delivery still `queued` cannot: its first attempt has not resolved
    yet, and a replay would race it (`409`).

    Redelivery is allowed even while the endpoint is currently disabled
    (auto-disabled after 20 consecutive failures) — that is precisely the
    state the dead letters you are trying to recover are stuck in, and making
    you re-enable the endpoint first would reset the failure count that is
    the evidence of what went wrong.

    A delivery is replayed once. Redelivering one that was already replayed
    sends the newest replay of that event again, and is refused with `409`
    while that replay is still `queued`. It is also refused with `409` while
    the endpoint holds 100 queued deliveries.

    Args:
        webhook_id (UUID):
        delivery_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookDeliveryRedeliverResponse202
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
delivery_id=delivery_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
