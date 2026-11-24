from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_webhook_deliveries_replay_dead_response_202 import PostWebhookDeliveriesReplayDeadResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{webhook_id}/deliveries/replay-dead".format(webhook_id=quote(str(webhook_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostWebhookDeliveriesReplayDeadResponse202 | None:
    if response.status_code == 202:
        response_202 = PostWebhookDeliveriesReplayDeadResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostWebhookDeliveriesReplayDeadResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookDeliveriesReplayDeadResponse202]:
    """ Replay Dead Webhook Deliveries

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Redelivers every currently `dead` delivery for this endpoint in one call,
    mirroring `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver`
    for the whole backlog instead of one at a time.

    Allowed even while the endpoint is disabled — an endpoint auto-disabled
    after 20 consecutive failures is exactly the situation with dead letters
    worth replaying, and requiring a re-enable first would reset the failure
    count that is the evidence of what broke.

    Each individual redelivery follows the same rules as the single-delivery
    endpoint (new row, same `eventId`, original `occurredAt`, a fresh
    `sequence`); a delivery that stops being eligible between listing and
    replay (e.g. it settled, or its endpoint was removed) is skipped rather
    than failing the whole batch.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped; if that replay died too, the replay is the one
    retried. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many and is refused with `409` while the endpoint is already at it;
    wait for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookDeliveriesReplayDeadResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookDeliveriesReplayDeadResponse202 | None:
    """ Replay Dead Webhook Deliveries

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Redelivers every currently `dead` delivery for this endpoint in one call,
    mirroring `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver`
    for the whole backlog instead of one at a time.

    Allowed even while the endpoint is disabled — an endpoint auto-disabled
    after 20 consecutive failures is exactly the situation with dead letters
    worth replaying, and requiring a re-enable first would reset the failure
    count that is the evidence of what broke.

    Each individual redelivery follows the same rules as the single-delivery
    endpoint (new row, same `eventId`, original `occurredAt`, a fresh
    `sequence`); a delivery that stops being eligible between listing and
    replay (e.g. it settled, or its endpoint was removed) is skipped rather
    than failing the whole batch.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped; if that replay died too, the replay is the one
    retried. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many and is refused with `409` while the endpoint is already at it;
    wait for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookDeliveriesReplayDeadResponse202
     """


    return sync_detailed(
        webhook_id=webhook_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookDeliveriesReplayDeadResponse202]:
    """ Replay Dead Webhook Deliveries

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Redelivers every currently `dead` delivery for this endpoint in one call,
    mirroring `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver`
    for the whole backlog instead of one at a time.

    Allowed even while the endpoint is disabled — an endpoint auto-disabled
    after 20 consecutive failures is exactly the situation with dead letters
    worth replaying, and requiring a re-enable first would reset the failure
    count that is the evidence of what broke.

    Each individual redelivery follows the same rules as the single-delivery
    endpoint (new row, same `eventId`, original `occurredAt`, a fresh
    `sequence`); a delivery that stops being eligible between listing and
    replay (e.g. it settled, or its endpoint was removed) is skipped rather
    than failing the whole batch.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped; if that replay died too, the replay is the one
    retried. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many and is refused with `409` while the endpoint is already at it;
    wait for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookDeliveriesReplayDeadResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookDeliveriesReplayDeadResponse202 | None:
    """ Replay Dead Webhook Deliveries

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Redelivers every currently `dead` delivery for this endpoint in one call,
    mirroring `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver`
    for the whole backlog instead of one at a time.

    Allowed even while the endpoint is disabled — an endpoint auto-disabled
    after 20 consecutive failures is exactly the situation with dead letters
    worth replaying, and requiring a re-enable first would reset the failure
    count that is the evidence of what broke.

    Each individual redelivery follows the same rules as the single-delivery
    endpoint (new row, same `eventId`, original `occurredAt`, a fresh
    `sequence`); a delivery that stops being eligible between listing and
    replay (e.g. it settled, or its endpoint was removed) is skipped rather
    than failing the whole batch.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped; if that replay died too, the replay is the one
    retried. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many and is refused with `409` while the endpoint is already at it;
    wait for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookDeliveriesReplayDeadResponse202
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
