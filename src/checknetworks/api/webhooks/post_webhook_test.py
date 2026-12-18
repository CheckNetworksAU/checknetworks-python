from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_webhook_test_body import PostWebhookTestBody
from ...models.post_webhook_test_response_202 import PostWebhookTestResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: UUID,
    *,
    body: PostWebhookTestBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{webhook_id}/test".format(webhook_id=quote(str(webhook_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostWebhookTestResponse202 | None:
    if response.status_code == 202:
        response_202 = PostWebhookTestResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostWebhookTestResponse202]:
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
    body: PostWebhookTestBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookTestResponse202]:
    """ Test a Webhook Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send. Each end user's keys have their own 10, apart from yours.

    Queues a `ping` event delivery to the endpoint, whatever its subscribed
    event list. Use it to check connectivity and authentication.

    Send an `eventType` to queue a sample of that event instead, in the
    event's own shape. Use it to test your handler for that event.

    Either way the delivery has `test: true` and its `data` describes
    nothing real. The call answers `409` if the endpoint is disabled, or
    already holds 100 queued deliveries.

    A key limited to one end user tests only that end user's endpoints. Any
    other endpoint is `404`. It may send a `ping`, or a sample of an SMS or
    fax event. Any other `eventType` is `422`.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PostWebhookTestBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookTestResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
body=body,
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
    body: PostWebhookTestBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookTestResponse202 | None:
    """ Test a Webhook Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send. Each end user's keys have their own 10, apart from yours.

    Queues a `ping` event delivery to the endpoint, whatever its subscribed
    event list. Use it to check connectivity and authentication.

    Send an `eventType` to queue a sample of that event instead, in the
    event's own shape. Use it to test your handler for that event.

    Either way the delivery has `test: true` and its `data` describes
    nothing real. The call answers `409` if the endpoint is disabled, or
    already holds 100 queued deliveries.

    A key limited to one end user tests only that end user's endpoints. Any
    other endpoint is `404`. It may send a `ping`, or a sample of an SMS or
    fax event. Any other `eventType` is `422`.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PostWebhookTestBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookTestResponse202
     """


    return sync_detailed(
        webhook_id=webhook_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostWebhookTestBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostWebhookTestResponse202]:
    """ Test a Webhook Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send. Each end user's keys have their own 10, apart from yours.

    Queues a `ping` event delivery to the endpoint, whatever its subscribed
    event list. Use it to check connectivity and authentication.

    Send an `eventType` to queue a sample of that event instead, in the
    event's own shape. Use it to test your handler for that event.

    Either way the delivery has `test: true` and its `data` describes
    nothing real. The call answers `409` if the endpoint is disabled, or
    already holds 100 queued deliveries.

    A key limited to one end user tests only that end user's endpoints. Any
    other endpoint is `404`. It may send a `ping`, or a sample of an SMS or
    fax event. Any other `eventType` is `422`.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PostWebhookTestBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostWebhookTestResponse202]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
body=body,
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
    body: PostWebhookTestBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostWebhookTestResponse202 | None:
    """ Test a Webhook Endpoint

     Limit: 10 per minute for the account (webhook send), shared by test, redeliver, replay-dead and
    event re-send. Each end user's keys have their own 10, apart from yours.

    Queues a `ping` event delivery to the endpoint, whatever its subscribed
    event list. Use it to check connectivity and authentication.

    Send an `eventType` to queue a sample of that event instead, in the
    event's own shape. Use it to test your handler for that event.

    Either way the delivery has `test: true` and its `data` describes
    nothing real. The call answers `409` if the endpoint is disabled, or
    already holds 100 queued deliveries.

    A key limited to one end user tests only that end user's endpoints. Any
    other endpoint is `404`. It may send a `ping`, or a sample of an SMS or
    fax event. Any other `eventType` is `422`.

    Args:
        webhook_id (UUID):
        idempotency_key (str | Unset):
        body (PostWebhookTestBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostWebhookTestResponse202
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
