from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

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



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostWebhookDeliveriesReplayDeadResponse202 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostWebhookDeliveriesReplayDeadResponse202]:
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
    event re-send. Each end user's keys have their own 10, apart from yours.

    Redelivers every `dead` delivery for this endpoint in one call. It does
    for the whole backlog what
    `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver` does for
    one delivery. A key limited to one end user replays only that end
    user's endpoints. Any other endpoint is `404`.

    It works even while the endpoint is disabled. An endpoint that we
    auto-disabled after 20 consecutive failures is the case with dead
    letters worth replaying. Re-enabling it first would reset the failure
    count, which is the evidence of what broke.

    Each redelivery follows the same rules as the single-delivery endpoint.
    It is a new delivery with the same `eventId`, the original `occurredAt`
    and a fresh `sequence`. A delivery that stops being eligible between
    listing and replay is skipped, and the rest still go. For example, it
    may have settled, or its endpoint may have been removed.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped. If that replay died too, the replay is the one we
    retry. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many. It answers `409` while the endpoint is already at 100. Wait
    for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    event re-send. Each end user's keys have their own 10, apart from yours.

    Redelivers every `dead` delivery for this endpoint in one call. It does
    for the whole backlog what
    `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver` does for
    one delivery. A key limited to one end user replays only that end
    user's endpoints. Any other endpoint is `404`.

    It works even while the endpoint is disabled. An endpoint that we
    auto-disabled after 20 consecutive failures is the case with dead
    letters worth replaying. Re-enabling it first would reset the failure
    count, which is the evidence of what broke.

    Each redelivery follows the same rules as the single-delivery endpoint.
    It is a new delivery with the same `eventId`, the original `occurredAt`
    and a fresh `sequence`. A delivery that stops being eligible between
    listing and replay is skipped, and the rest still go. For example, it
    may have settled, or its endpoint may have been removed.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped. If that replay died too, the replay is the one we
    retry. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many. It answers `409` while the endpoint is already at 100. Wait
    for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    event re-send. Each end user's keys have their own 10, apart from yours.

    Redelivers every `dead` delivery for this endpoint in one call. It does
    for the whole backlog what
    `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver` does for
    one delivery. A key limited to one end user replays only that end
    user's endpoints. Any other endpoint is `404`.

    It works even while the endpoint is disabled. An endpoint that we
    auto-disabled after 20 consecutive failures is the case with dead
    letters worth replaying. Re-enabling it first would reset the failure
    count, which is the evidence of what broke.

    Each redelivery follows the same rules as the single-delivery endpoint.
    It is a new delivery with the same `eventId`, the original `occurredAt`
    and a fresh `sequence`. A delivery that stops being eligible between
    listing and replay is skipped, and the rest still go. For example, it
    may have settled, or its endpoint may have been removed.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped. If that replay died too, the replay is the one we
    retry. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many. It answers `409` while the endpoint is already at 100. Wait
    for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    event re-send. Each end user's keys have their own 10, apart from yours.

    Redelivers every `dead` delivery for this endpoint in one call. It does
    for the whole backlog what
    `POST /webhooks/{webhookId}/deliveries/{deliveryId}/redeliver` does for
    one delivery. A key limited to one end user replays only that end
    user's endpoints. Any other endpoint is `404`.

    It works even while the endpoint is disabled. An endpoint that we
    auto-disabled after 20 consecutive failures is the case with dead
    letters worth replaying. Re-enabling it first would reset the failure
    count, which is the evidence of what broke.

    Each redelivery follows the same rules as the single-delivery endpoint.
    It is a new delivery with the same `eventId`, the original `occurredAt`
    and a fresh `sequence`. A delivery that stops being eligible between
    listing and replay is skipped, and the rest still go. For example, it
    may have settled, or its endpoint may have been removed.

    Each delivery is replayed once. A dead delivery that was already
    replayed is skipped. If that replay died too, the replay is the one we
    retry. Calling this again therefore queues nothing for deliveries it
    already replayed.

    An endpoint holds at most 100 queued deliveries. The call replays up to
    that many. It answers `409` while the endpoint is already at 100. Wait
    for the queue to settle, then call again.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookDeliveriesReplayDeadResponse202
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
