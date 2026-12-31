from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_orders_expand_item import check_get_data_orders_expand_item
from ...models.get_data_orders_expand_item import GetDataOrdersExpandItem
from ...models.get_data_orders_needs_attention import check_get_data_orders_needs_attention
from ...models.get_data_orders_needs_attention import GetDataOrdersNeedsAttention
from ...models.get_data_orders_network_item import check_get_data_orders_network_item
from ...models.get_data_orders_network_item import GetDataOrdersNetworkItem
from ...models.get_data_orders_response_200 import GetDataOrdersResponse200
from ...models.get_data_orders_sort import check_get_data_orders_sort
from ...models.get_data_orders_sort import GetDataOrdersSort
from ...models.get_data_orders_status_item import check_get_data_orders_status_item
from ...models.get_data_orders_status_item import GetDataOrdersStatusItem
from ...models.get_data_orders_type_item import check_get_data_orders_type_item
from ...models.get_data_orders_type_item import GetDataOrdersTypeItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    type_: list[GetDataOrdersTypeItem] | Unset = UNSET,
    status: list[GetDataOrdersStatusItem] | Unset = UNSET,
    network: list[GetDataOrdersNetworkItem] | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_reference: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    expand: list[GetDataOrdersExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataOrdersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataOrdersNeedsAttention | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_type_: list[str] | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = []
        for type_item_data in type_:
            type_item: str = type_item_data
            json_type_.append(type_item)


    params["type"] = json_type_

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_network: list[str] | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = []
        for network_item_data in network:
            network_item: str = network_item_data
            json_network.append(network_item)


    params["network"] = json_network

    params["locationId"] = location_id

    params["orderReference"] = order_reference

    json_tag: list[str] | Unset = UNSET
    if not isinstance(tag, Unset):
        json_tag = tag


    params["tag"] = json_tag

    json_expand: list[str] | Unset = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item: str = expand_item_data
            json_expand.append(expand_item)


    params["expand"] = json_expand

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    json_needs_attention: str | Unset = UNSET
    if not isinstance(needs_attention, Unset):
        json_needs_attention = needs_attention

    params["needsAttention"] = json_needs_attention

    params["endUser"] = end_user

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataOrdersResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    type_: list[GetDataOrdersTypeItem] | Unset = UNSET,
    status: list[GetDataOrdersStatusItem] | Unset = UNSET,
    network: list[GetDataOrdersNetworkItem] | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_reference: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    expand: list[GetDataOrdersExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataOrdersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataOrdersNeedsAttention | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetDataOrdersResponse200]:
    """ List Your Orders

     Lists your orders on every network, newest first. Each is a summary row
    with enough to act on. Its `href` (GET /data/orders/{orderId}) returns the
    whole order.

    An open order is always listed, however long ago it last changed. A
    parked or waiting order stays until it ends. Without `status` or
    `updatedSince`, completed and failed orders are listed for the **last 30
    days**. Send `status=completed`, `status=failed` or an `updatedSince` to
    reach older ones. The list is paged like every list.

    Narrow the list with `status` (`open` is every order not finished),
    `type`, `network`, `locationId`, `orderReference`, `endUser`, `tag` and
    `updatedSince`. A value outside its set or its form is `422`. It never
    gives you a wider list instead. `q` searches the order id, PND, your
    order reference and the location id.

    Send `expand=service` to get each order's service in full in the same
    call.

    An order appears here once it is placed with the carrier, or once it is
    waiting for your appointment or port. A waiting order is listed under
    its PND.

    Args:
        type_ (list[GetDataOrdersTypeItem] | Unset):
        status (list[GetDataOrdersStatusItem] | Unset):
        network (list[GetDataOrdersNetworkItem] | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        order_reference (str | Unset):  Example: ACME-1042.
        tag (list[str] | Unset):
        expand (list[GetDataOrdersExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataOrdersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataOrdersNeedsAttention | Unset):
        end_user (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrdersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
network=network,
location_id=location_id,
order_reference=order_reference,
tag=tag,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
end_user=end_user,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    type_: list[GetDataOrdersTypeItem] | Unset = UNSET,
    status: list[GetDataOrdersStatusItem] | Unset = UNSET,
    network: list[GetDataOrdersNetworkItem] | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_reference: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    expand: list[GetDataOrdersExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataOrdersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataOrdersNeedsAttention | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetDataOrdersResponse200 | None:
    """ List Your Orders

     Lists your orders on every network, newest first. Each is a summary row
    with enough to act on. Its `href` (GET /data/orders/{orderId}) returns the
    whole order.

    An open order is always listed, however long ago it last changed. A
    parked or waiting order stays until it ends. Without `status` or
    `updatedSince`, completed and failed orders are listed for the **last 30
    days**. Send `status=completed`, `status=failed` or an `updatedSince` to
    reach older ones. The list is paged like every list.

    Narrow the list with `status` (`open` is every order not finished),
    `type`, `network`, `locationId`, `orderReference`, `endUser`, `tag` and
    `updatedSince`. A value outside its set or its form is `422`. It never
    gives you a wider list instead. `q` searches the order id, PND, your
    order reference and the location id.

    Send `expand=service` to get each order's service in full in the same
    call.

    An order appears here once it is placed with the carrier, or once it is
    waiting for your appointment or port. A waiting order is listed under
    its PND.

    Args:
        type_ (list[GetDataOrdersTypeItem] | Unset):
        status (list[GetDataOrdersStatusItem] | Unset):
        network (list[GetDataOrdersNetworkItem] | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        order_reference (str | Unset):  Example: ACME-1042.
        tag (list[str] | Unset):
        expand (list[GetDataOrdersExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataOrdersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataOrdersNeedsAttention | Unset):
        end_user (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrdersResponse200
     """


    return sync_detailed(
        client=client,
type_=type_,
status=status,
network=network,
location_id=location_id,
order_reference=order_reference,
tag=tag,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
end_user=end_user,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    type_: list[GetDataOrdersTypeItem] | Unset = UNSET,
    status: list[GetDataOrdersStatusItem] | Unset = UNSET,
    network: list[GetDataOrdersNetworkItem] | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_reference: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    expand: list[GetDataOrdersExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataOrdersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataOrdersNeedsAttention | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetDataOrdersResponse200]:
    """ List Your Orders

     Lists your orders on every network, newest first. Each is a summary row
    with enough to act on. Its `href` (GET /data/orders/{orderId}) returns the
    whole order.

    An open order is always listed, however long ago it last changed. A
    parked or waiting order stays until it ends. Without `status` or
    `updatedSince`, completed and failed orders are listed for the **last 30
    days**. Send `status=completed`, `status=failed` or an `updatedSince` to
    reach older ones. The list is paged like every list.

    Narrow the list with `status` (`open` is every order not finished),
    `type`, `network`, `locationId`, `orderReference`, `endUser`, `tag` and
    `updatedSince`. A value outside its set or its form is `422`. It never
    gives you a wider list instead. `q` searches the order id, PND, your
    order reference and the location id.

    Send `expand=service` to get each order's service in full in the same
    call.

    An order appears here once it is placed with the carrier, or once it is
    waiting for your appointment or port. A waiting order is listed under
    its PND.

    Args:
        type_ (list[GetDataOrdersTypeItem] | Unset):
        status (list[GetDataOrdersStatusItem] | Unset):
        network (list[GetDataOrdersNetworkItem] | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        order_reference (str | Unset):  Example: ACME-1042.
        tag (list[str] | Unset):
        expand (list[GetDataOrdersExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataOrdersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataOrdersNeedsAttention | Unset):
        end_user (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrdersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
network=network,
location_id=location_id,
order_reference=order_reference,
tag=tag,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
end_user=end_user,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    type_: list[GetDataOrdersTypeItem] | Unset = UNSET,
    status: list[GetDataOrdersStatusItem] | Unset = UNSET,
    network: list[GetDataOrdersNetworkItem] | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_reference: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    expand: list[GetDataOrdersExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataOrdersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataOrdersNeedsAttention | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetDataOrdersResponse200 | None:
    """ List Your Orders

     Lists your orders on every network, newest first. Each is a summary row
    with enough to act on. Its `href` (GET /data/orders/{orderId}) returns the
    whole order.

    An open order is always listed, however long ago it last changed. A
    parked or waiting order stays until it ends. Without `status` or
    `updatedSince`, completed and failed orders are listed for the **last 30
    days**. Send `status=completed`, `status=failed` or an `updatedSince` to
    reach older ones. The list is paged like every list.

    Narrow the list with `status` (`open` is every order not finished),
    `type`, `network`, `locationId`, `orderReference`, `endUser`, `tag` and
    `updatedSince`. A value outside its set or its form is `422`. It never
    gives you a wider list instead. `q` searches the order id, PND, your
    order reference and the location id.

    Send `expand=service` to get each order's service in full in the same
    call.

    An order appears here once it is placed with the carrier, or once it is
    waiting for your appointment or port. A waiting order is listed under
    its PND.

    Args:
        type_ (list[GetDataOrdersTypeItem] | Unset):
        status (list[GetDataOrdersStatusItem] | Unset):
        network (list[GetDataOrdersNetworkItem] | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        order_reference (str | Unset):  Example: ACME-1042.
        tag (list[str] | Unset):
        expand (list[GetDataOrdersExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataOrdersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataOrdersNeedsAttention | Unset):
        end_user (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,
status=status,
network=network,
location_id=location_id,
order_reference=order_reference,
tag=tag,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
end_user=end_user,
brand=brand,

    )).parsed
