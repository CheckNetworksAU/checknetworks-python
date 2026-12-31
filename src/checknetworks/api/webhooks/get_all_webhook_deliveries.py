from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_all_webhook_deliveries_response_200 import GetAllWebhookDeliveriesResponse200
from ...models.get_all_webhook_deliveries_sort import check_get_all_webhook_deliveries_sort
from ...models.get_all_webhook_deliveries_sort import GetAllWebhookDeliveriesSort
from ...models.get_all_webhook_deliveries_status_item import check_get_all_webhook_deliveries_status_item
from ...models.get_all_webhook_deliveries_status_item import GetAllWebhookDeliveriesStatusItem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    endpoint: str | Unset = UNSET,
    status: list[GetAllWebhookDeliveriesStatusItem] | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetAllWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["endpoint"] = endpoint

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_event_id: str | Unset = UNSET
    if not isinstance(event_id, Unset):
        json_event_id = str(event_id)
    params["eventId"] = json_event_id

    params["eventType"] = event_type

    params["from"] = from_

    params["to"] = to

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

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/deliveries",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAllWebhookDeliveriesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllWebhookDeliveriesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAllWebhookDeliveriesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    endpoint: str | Unset = UNSET,
    status: list[GetAllWebhookDeliveriesStatusItem] | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetAllWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetAllWebhookDeliveriesResponse200]:
    """ List All Webhook Deliveries

     Every delivery to every one of your endpoints, removed ones included,
    most recent first. Each delivery's `webhookId` says which endpoint it
    went to. Filter to one endpoint with `endpoint`. The other filters are
    the same as an endpoint's own list.

    It pages like that list too. Page with `page`, or follow `nextCursor` and
    pass it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only. `q` searches the event type
    and event id.

    A key limited to one end user sees only the deliveries to that end
    user's endpoints. Any other key sees only those to your own endpoints.

    Args:
        endpoint (str | Unset):
        status (list[GetAllWebhookDeliveriesStatusItem] | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetAllWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllWebhookDeliveriesResponse200]
     """


    kwargs = _get_kwargs(
        endpoint=endpoint,
status=status,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    endpoint: str | Unset = UNSET,
    status: list[GetAllWebhookDeliveriesStatusItem] | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetAllWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetAllWebhookDeliveriesResponse200 | None:
    """ List All Webhook Deliveries

     Every delivery to every one of your endpoints, removed ones included,
    most recent first. Each delivery's `webhookId` says which endpoint it
    went to. Filter to one endpoint with `endpoint`. The other filters are
    the same as an endpoint's own list.

    It pages like that list too. Page with `page`, or follow `nextCursor` and
    pass it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only. `q` searches the event type
    and event id.

    A key limited to one end user sees only the deliveries to that end
    user's endpoints. Any other key sees only those to your own endpoints.

    Args:
        endpoint (str | Unset):
        status (list[GetAllWebhookDeliveriesStatusItem] | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetAllWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllWebhookDeliveriesResponse200
     """


    return sync_detailed(
        client=client,
endpoint=endpoint,
status=status,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    endpoint: str | Unset = UNSET,
    status: list[GetAllWebhookDeliveriesStatusItem] | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetAllWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetAllWebhookDeliveriesResponse200]:
    """ List All Webhook Deliveries

     Every delivery to every one of your endpoints, removed ones included,
    most recent first. Each delivery's `webhookId` says which endpoint it
    went to. Filter to one endpoint with `endpoint`. The other filters are
    the same as an endpoint's own list.

    It pages like that list too. Page with `page`, or follow `nextCursor` and
    pass it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only. `q` searches the event type
    and event id.

    A key limited to one end user sees only the deliveries to that end
    user's endpoints. Any other key sees only those to your own endpoints.

    Args:
        endpoint (str | Unset):
        status (list[GetAllWebhookDeliveriesStatusItem] | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetAllWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllWebhookDeliveriesResponse200]
     """


    kwargs = _get_kwargs(
        endpoint=endpoint,
status=status,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    endpoint: str | Unset = UNSET,
    status: list[GetAllWebhookDeliveriesStatusItem] | Unset = UNSET,
    event_id: UUID | Unset = UNSET,
    event_type: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetAllWebhookDeliveriesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetAllWebhookDeliveriesResponse200 | None:
    """ List All Webhook Deliveries

     Every delivery to every one of your endpoints, removed ones included,
    most recent first. Each delivery's `webhookId` says which endpoint it
    went to. Filter to one endpoint with `endpoint`. The other filters are
    the same as an endpoint's own list.

    It pages like that list too. Page with `page`, or follow `nextCursor` and
    pass it back as `cursor` until it is `null`. A cursor page carries
    `perPage`, `nextCursor` and `results` only. `q` searches the event type
    and event id.

    A key limited to one end user sees only the deliveries to that end
    user's endpoints. Any other key sees only those to your own endpoints.

    Args:
        endpoint (str | Unset):
        status (list[GetAllWebhookDeliveriesStatusItem] | Unset):
        event_id (UUID | Unset):
        event_type (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetAllWebhookDeliveriesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllWebhookDeliveriesResponse200
     """


    return (await asyncio_detailed(
        client=client,
endpoint=endpoint,
status=status,
event_id=event_id,
event_type=event_type,
from_=from_,
to=to,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
