from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_webhook_deliveries_response_200 import GetWebhookDeliveriesResponse200
from ...models.get_webhook_deliveries_sort import check_get_webhook_deliveries_sort
from ...models.get_webhook_deliveries_sort import GetWebhookDeliveriesSort
from ...models.get_webhook_deliveries_status_item import check_get_webhook_deliveries_status_item
from ...models.get_webhook_deliveries_status_item import GetWebhookDeliveriesStatusItem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    webhook_id: UUID,
    *,
    status: list[GetWebhookDeliveriesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    json_event_id: str | Unset = UNSET
    if not isinstance(event_id, Unset):
        json_event_id = str(event_id)
    params["eventId"] = json_event_id

    params["eventType"] = event_type

    params["from"] = from_

    params["to"] = to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/{webhook_id}/deliveries".format(webhook_id=quote(str(webhook_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetWebhookDeliveriesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetWebhookDeliveriesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetWebhookDeliveriesResponse200]:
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
    status: list[GetWebhookDeliveriesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,

) -> Response[Error | GetWebhookDeliveriesResponse200]:
    """ List Webhook Deliveries

     The endpoint's delivery history, most recent first. It shows what we
    sent, when, what your endpoint answered, and why an attempt failed.

    Use it to answer whether an event reached you, without raising a support
    ticket. Filter to `dead` to see only what exhausted its retries or was
    never attempted. A `dead` delivery with `attempts: 0` is an event that
    occurred while the endpoint was disabled. We recorded it but did not send
    it. Replay-dead delivers it after you re-enable the endpoint.

    We keep the history even after the endpoint is removed.

    To walk the whole history while new deliveries are made, follow
    `nextCursor` and pass it back as `cursor` until it is `null`. A cursor
    page carries `perPage`, `nextCursor` and `results` only. `q` searches
    the event type and event id.

    A key limited to one end user reads the history of that end user's
    endpoints only. Any other endpoint is `404`, as a missing one is.

    Args:
        webhook_id (UUID):
        status (list[GetWebhookDeliveriesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhookDeliveriesResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
status=status,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    status: list[GetWebhookDeliveriesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,

) -> Error | GetWebhookDeliveriesResponse200 | None:
    """ List Webhook Deliveries

     The endpoint's delivery history, most recent first. It shows what we
    sent, when, what your endpoint answered, and why an attempt failed.

    Use it to answer whether an event reached you, without raising a support
    ticket. Filter to `dead` to see only what exhausted its retries or was
    never attempted. A `dead` delivery with `attempts: 0` is an event that
    occurred while the endpoint was disabled. We recorded it but did not send
    it. Replay-dead delivers it after you re-enable the endpoint.

    We keep the history even after the endpoint is removed.

    To walk the whole history while new deliveries are made, follow
    `nextCursor` and pass it back as `cursor` until it is `null`. A cursor
    page carries `perPage`, `nextCursor` and `results` only. `q` searches
    the event type and event id.

    A key limited to one end user reads the history of that end user's
    endpoints only. Any other endpoint is `404`, as a missing one is.

    Args:
        webhook_id (UUID):
        status (list[GetWebhookDeliveriesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhookDeliveriesResponse200
     """


    return sync_detailed(
        webhook_id=webhook_id,
client=client,
status=status,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,

    ).parsed

async def asyncio_detailed(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    status: list[GetWebhookDeliveriesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,

) -> Response[Error | GetWebhookDeliveriesResponse200]:
    """ List Webhook Deliveries

     The endpoint's delivery history, most recent first. It shows what we
    sent, when, what your endpoint answered, and why an attempt failed.

    Use it to answer whether an event reached you, without raising a support
    ticket. Filter to `dead` to see only what exhausted its retries or was
    never attempted. A `dead` delivery with `attempts: 0` is an event that
    occurred while the endpoint was disabled. We recorded it but did not send
    it. Replay-dead delivers it after you re-enable the endpoint.

    We keep the history even after the endpoint is removed.

    To walk the whole history while new deliveries are made, follow
    `nextCursor` and pass it back as `cursor` until it is `null`. A cursor
    page carries `perPage`, `nextCursor` and `results` only. `q` searches
    the event type and event id.

    A key limited to one end user reads the history of that end user's
    endpoints only. Any other endpoint is `404`, as a missing one is.

    Args:
        webhook_id (UUID):
        status (list[GetWebhookDeliveriesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhookDeliveriesResponse200]
     """


    kwargs = _get_kwargs(
        webhook_id=webhook_id,
status=status,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
    status: list[GetWebhookDeliveriesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,

) -> Error | GetWebhookDeliveriesResponse200 | None:
    """ List Webhook Deliveries

     The endpoint's delivery history, most recent first. It shows what we
    sent, when, what your endpoint answered, and why an attempt failed.

    Use it to answer whether an event reached you, without raising a support
    ticket. Filter to `dead` to see only what exhausted its retries or was
    never attempted. A `dead` delivery with `attempts: 0` is an event that
    occurred while the endpoint was disabled. We recorded it but did not send
    it. Replay-dead delivers it after you re-enable the endpoint.

    We keep the history even after the endpoint is removed.

    To walk the whole history while new deliveries are made, follow
    `nextCursor` and pass it back as `cursor` until it is `null`. A cursor
    page carries `perPage`, `nextCursor` and `results` only. `q` searches
    the event type and event id.

    A key limited to one end user reads the history of that end user's
    endpoints only. Any other endpoint is `404`, as a missing one is.

    Args:
        webhook_id (UUID):
        status (list[GetWebhookDeliveriesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhookDeliveriesResponse200
     """


    return (await asyncio_detailed(
        webhook_id=webhook_id,
client=client,
status=status,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,

    )).parsed
