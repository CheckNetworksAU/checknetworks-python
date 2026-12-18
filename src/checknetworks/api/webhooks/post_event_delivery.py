from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_event_delivery_body import PostEventDeliveryBody
from ...models.post_event_delivery_response_202 import PostEventDeliveryResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    event_id: UUID,
    *,
    body: PostEventDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/events/{event_id}/deliveries".format(event_id=quote(str(event_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostEventDeliveryResponse202 | None:
    if response.status_code == 202:
        response_202 = PostEventDeliveryResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostEventDeliveryResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    event_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostEventDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEventDeliveryResponse202]:
    """ Send an Event to an Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends one event of the last 30 days to one of your webhook endpoints, as
    a new delivery. Use it for an event your receiver missed.

    We keep only an event that one of your endpoints subscribed to when it
    happened, so only such an event can be sent. It can go to any of your
    endpoints, including one registered since.

    The delivery carries the event's **own `eventId`** and its original
    `occurredAt`, so a handler that de-duplicates on `eventId` sees the same
    event. It carries the endpoint's next `sequence`. We send it whether or
    not the endpoint subscribes to the event's type, and while the endpoint
    is disabled, as a redelivery is.

    An endpoint that is not your account's answers `404`. The call answers
    `409` while the endpoint holds 100 queued deliveries.

    Args:
        event_id (UUID):
        idempotency_key (str | Unset):
        body (PostEventDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEventDeliveryResponse202]
     """


    kwargs = _get_kwargs(
        event_id=event_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    event_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostEventDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEventDeliveryResponse202 | None:
    """ Send an Event to an Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends one event of the last 30 days to one of your webhook endpoints, as
    a new delivery. Use it for an event your receiver missed.

    We keep only an event that one of your endpoints subscribed to when it
    happened, so only such an event can be sent. It can go to any of your
    endpoints, including one registered since.

    The delivery carries the event's **own `eventId`** and its original
    `occurredAt`, so a handler that de-duplicates on `eventId` sees the same
    event. It carries the endpoint's next `sequence`. We send it whether or
    not the endpoint subscribes to the event's type, and while the endpoint
    is disabled, as a redelivery is.

    An endpoint that is not your account's answers `404`. The call answers
    `409` while the endpoint holds 100 queued deliveries.

    Args:
        event_id (UUID):
        idempotency_key (str | Unset):
        body (PostEventDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEventDeliveryResponse202
     """


    return sync_detailed(
        event_id=event_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    event_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostEventDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEventDeliveryResponse202]:
    """ Send an Event to an Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends one event of the last 30 days to one of your webhook endpoints, as
    a new delivery. Use it for an event your receiver missed.

    We keep only an event that one of your endpoints subscribed to when it
    happened, so only such an event can be sent. It can go to any of your
    endpoints, including one registered since.

    The delivery carries the event's **own `eventId`** and its original
    `occurredAt`, so a handler that de-duplicates on `eventId` sees the same
    event. It carries the endpoint's next `sequence`. We send it whether or
    not the endpoint subscribes to the event's type, and while the endpoint
    is disabled, as a redelivery is.

    An endpoint that is not your account's answers `404`. The call answers
    `409` while the endpoint holds 100 queued deliveries.

    Args:
        event_id (UUID):
        idempotency_key (str | Unset):
        body (PostEventDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEventDeliveryResponse202]
     """


    kwargs = _get_kwargs(
        event_id=event_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    event_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostEventDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEventDeliveryResponse202 | None:
    """ Send an Event to an Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send.

    Sends one event of the last 30 days to one of your webhook endpoints, as
    a new delivery. Use it for an event your receiver missed.

    We keep only an event that one of your endpoints subscribed to when it
    happened, so only such an event can be sent. It can go to any of your
    endpoints, including one registered since.

    The delivery carries the event's **own `eventId`** and its original
    `occurredAt`, so a handler that de-duplicates on `eventId` sees the same
    event. It carries the endpoint's next `sequence`. We send it whether or
    not the endpoint subscribes to the event's type, and while the endpoint
    is disabled, as a redelivery is.

    An endpoint that is not your account's answers `404`. The call answers
    `409` while the endpoint holds 100 queued deliveries.

    Args:
        event_id (UUID):
        idempotency_key (str | Unset):
        body (PostEventDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEventDeliveryResponse202
     """


    return (await asyncio_detailed(
        event_id=event_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
