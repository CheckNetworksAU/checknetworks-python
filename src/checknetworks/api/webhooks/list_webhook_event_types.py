from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_webhook_event_types_response_200 import ListWebhookEventTypesResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/event-types",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListWebhookEventTypesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListWebhookEventTypesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListWebhookEventTypesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListWebhookEventTypesResponse200]:
    """ List Webhook Event Types

     >**Required Scope(s):** webhooks:read

    The values `events` accepts when you register or update a webhook. `*`
    subscribes to every event, including ones added later.

    Fetch this list rather than hardcoding one. It grows as we add events, and
    we reject a value that is not on it. `ping` is not listed. You never
    subscribe to it, and the test call sends it to any webhook.

    Each item has the shape `GET /watch/event-types` uses, with a label to show
    a reader. `referenceType` is always null here.

    A key limited to one end user is shown only the SMS and fax events it may
    subscribe to, and not `*`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWebhookEventTypesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListWebhookEventTypesResponse200 | None:
    """ List Webhook Event Types

     >**Required Scope(s):** webhooks:read

    The values `events` accepts when you register or update a webhook. `*`
    subscribes to every event, including ones added later.

    Fetch this list rather than hardcoding one. It grows as we add events, and
    we reject a value that is not on it. `ping` is not listed. You never
    subscribe to it, and the test call sends it to any webhook.

    Each item has the shape `GET /watch/event-types` uses, with a label to show
    a reader. `referenceType` is always null here.

    A key limited to one end user is shown only the SMS and fax events it may
    subscribe to, and not `*`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWebhookEventTypesResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListWebhookEventTypesResponse200]:
    """ List Webhook Event Types

     >**Required Scope(s):** webhooks:read

    The values `events` accepts when you register or update a webhook. `*`
    subscribes to every event, including ones added later.

    Fetch this list rather than hardcoding one. It grows as we add events, and
    we reject a value that is not on it. `ping` is not listed. You never
    subscribe to it, and the test call sends it to any webhook.

    Each item has the shape `GET /watch/event-types` uses, with a label to show
    a reader. `referenceType` is always null here.

    A key limited to one end user is shown only the SMS and fax events it may
    subscribe to, and not `*`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWebhookEventTypesResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListWebhookEventTypesResponse200 | None:
    """ List Webhook Event Types

     >**Required Scope(s):** webhooks:read

    The values `events` accepts when you register or update a webhook. `*`
    subscribes to every event, including ones added later.

    Fetch this list rather than hardcoding one. It grows as we add events, and
    we reject a value that is not on it. `ping` is not listed. You never
    subscribe to it, and the test call sends it to any webhook.

    Each item has the shape `GET /watch/event-types` uses, with a label to show
    a reader. `referenceType` is always null here.

    A key limited to one end user is shown only the SMS and fax events it may
    subscribe to, and not `*`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWebhookEventTypesResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
