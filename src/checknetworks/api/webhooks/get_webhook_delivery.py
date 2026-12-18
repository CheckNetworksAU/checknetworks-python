from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_webhook_delivery_response_200 import GetWebhookDeliveryResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: str,
    delivery_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/{webhook_id}/deliveries/{delivery_id}".format(webhook_id=quote(str(webhook_id), safe=""),delivery_id=quote(str(delivery_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetWebhookDeliveryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetWebhookDeliveryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetWebhookDeliveryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: str,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetWebhookDeliveryResponse200]:
    """ Get Webhook Delivery

     One delivery. It shows what we sent, when we sent it and what your
    endpoint answered. A delivery of another endpoint or another account
    answers `404`. A key limited to one end user reads only deliveries to
    that end user's endpoints, and any other is `404` too.

    Args:
        webhook_id (str):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhookDeliveryResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
delivery_id=delivery_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    webhook_id: str,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetWebhookDeliveryResponse200 | None:
    """ Get Webhook Delivery

     One delivery. It shows what we sent, when we sent it and what your
    endpoint answered. A delivery of another endpoint or another account
    answers `404`. A key limited to one end user reads only deliveries to
    that end user's endpoints, and any other is `404` too.

    Args:
        webhook_id (str):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhookDeliveryResponse200
     """


    return sync_detailed(
        webhook_id=webhook_id,
delivery_id=delivery_id,
client=client,

    ).parsed

async def asyncio_detailed(
    webhook_id: str,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetWebhookDeliveryResponse200]:
    """ Get Webhook Delivery

     One delivery. It shows what we sent, when we sent it and what your
    endpoint answered. A delivery of another endpoint or another account
    answers `404`. A key limited to one end user reads only deliveries to
    that end user's endpoints, and any other is `404` too.

    Args:
        webhook_id (str):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhookDeliveryResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
delivery_id=delivery_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    webhook_id: str,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetWebhookDeliveryResponse200 | None:
    """ Get Webhook Delivery

     One delivery. It shows what we sent, when we sent it and what your
    endpoint answered. A delivery of another endpoint or another account
    answers `404`. A key limited to one end user reads only deliveries to
    that end user's endpoints, and any other is `404` too.

    Args:
        webhook_id (str):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhookDeliveryResponse200
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
delivery_id=delivery_id,
client=client,

    )).parsed
