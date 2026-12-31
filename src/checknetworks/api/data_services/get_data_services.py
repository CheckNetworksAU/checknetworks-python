from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_services_expand_item import check_get_data_services_expand_item
from ...models.get_data_services_expand_item import GetDataServicesExpandItem
from ...models.get_data_services_needs_attention import check_get_data_services_needs_attention
from ...models.get_data_services_needs_attention import GetDataServicesNeedsAttention
from ...models.get_data_services_network_item import check_get_data_services_network_item
from ...models.get_data_services_network_item import GetDataServicesNetworkItem
from ...models.get_data_services_online import check_get_data_services_online
from ...models.get_data_services_online import GetDataServicesOnline
from ...models.get_data_services_response_200 import GetDataServicesResponse200
from ...models.get_data_services_sort import check_get_data_services_sort
from ...models.get_data_services_sort import GetDataServicesSort
from ...models.get_data_services_status_item import check_get_data_services_status_item
from ...models.get_data_services_status_item import GetDataServicesStatusItem
from ...models.get_data_services_technology_item import check_get_data_services_technology_item
from ...models.get_data_services_technology_item import GetDataServicesTechnologyItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    network: list[GetDataServicesNetworkItem] | Unset = UNSET,
    status: list[GetDataServicesStatusItem] | Unset = UNSET,
    expand: list[GetDataServicesExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataServicesSort | Unset = UNSET,
    technology: list[GetDataServicesTechnologyItem] | Unset = UNSET,
    customer_reference: str | Unset = UNSET,
    plan: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataServicesNeedsAttention | Unset = UNSET,
    online: GetDataServicesOnline | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_network: list[str] | Unset = UNSET
    if not isinstance(network, Unset):
        json_network = []
        for network_item_data in network:
            network_item: str = network_item_data
            json_network.append(network_item)


    params["network"] = json_network

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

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

    json_technology: list[str] | Unset = UNSET
    if not isinstance(technology, Unset):
        json_technology = []
        for technology_item_data in technology:
            technology_item: str = technology_item_data
            json_technology.append(technology_item)


    params["technology"] = json_technology

    params["customerReference"] = customer_reference

    params["plan"] = plan

    params["locationId"] = location_id

    json_tag: list[str] | Unset = UNSET
    if not isinstance(tag, Unset):
        json_tag = tag


    params["tag"] = json_tag

    params["q"] = q

    params["externalRef"] = external_ref

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    json_needs_attention: str | Unset = UNSET
    if not isinstance(needs_attention, Unset):
        json_needs_attention = needs_attention

    params["needsAttention"] = json_needs_attention

    json_online: str | Unset = UNSET
    if not isinstance(online, Unset):
        json_online = online

    params["online"] = json_online

    params["endUser"] = end_user

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServicesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServicesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServicesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    network: list[GetDataServicesNetworkItem] | Unset = UNSET,
    status: list[GetDataServicesStatusItem] | Unset = UNSET,
    expand: list[GetDataServicesExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataServicesSort | Unset = UNSET,
    technology: list[GetDataServicesTechnologyItem] | Unset = UNSET,
    customer_reference: str | Unset = UNSET,
    plan: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataServicesNeedsAttention | Unset = UNSET,
    online: GetDataServicesOnline | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetDataServicesResponse200]:
    """ List Your Services

     Lists every data service you hold, on NBN and Opticomm, in one shape. The
    most recently requested comes first, as the portal's Services list opens.
    Narrow the list with `network`, `status`, `endUser`, `technology`,
    `customerReference`, `plan`, `locationId` or `tag`. They work as the
    portal's filters of the same names do. A value outside its set or its
    form is `422`. It never gives you a wider list instead. `q` searches what
    the portal's search does. That is the product and service references,
    the RADIUS username, the carrier order, the address, your customer
    reference, and the end user's reference and name.

    Send `expand=endUser` to get each service's end user in full, as
    `endUserDetail`, in the same call.

    Each service says whether it is `online` now and when it was
    `lastSeenAt`, so you need not ask `GET /data/radius/{ref}/online` for
    each. `online=true` or `online=false` narrows the list. Both are null
    for a service the carrier's RADIUS authenticates, which `online` never
    matches.

    A connect still in flight is an order (GET /data/orders), not a service.
    It appears here once it is live.

    A service with no request date comes after every service that has one.
    An example is a service taken over from another provider. This holds in
    the default order and in any `sort`. So does any service with no value
    in the field a `sort` names, such as `activatedAt` before it is live.

    Args:
        network (list[GetDataServicesNetworkItem] | Unset):
        status (list[GetDataServicesStatusItem] | Unset):
        expand (list[GetDataServicesExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataServicesSort | Unset):
        technology (list[GetDataServicesTechnologyItem] | Unset):
        customer_reference (str | Unset):  Example: CUST-0042.
        plan (str | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        tag (list[str] | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataServicesNeedsAttention | Unset):
        online (GetDataServicesOnline | Unset):
        end_user (str | Unset):  Example: 100042.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServicesResponse200]
     """


    kwargs = _get_kwargs(
        network=network,
status=status,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
technology=technology,
customer_reference=customer_reference,
plan=plan,
location_id=location_id,
tag=tag,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
online=online,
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
    network: list[GetDataServicesNetworkItem] | Unset = UNSET,
    status: list[GetDataServicesStatusItem] | Unset = UNSET,
    expand: list[GetDataServicesExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataServicesSort | Unset = UNSET,
    technology: list[GetDataServicesTechnologyItem] | Unset = UNSET,
    customer_reference: str | Unset = UNSET,
    plan: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataServicesNeedsAttention | Unset = UNSET,
    online: GetDataServicesOnline | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetDataServicesResponse200 | None:
    """ List Your Services

     Lists every data service you hold, on NBN and Opticomm, in one shape. The
    most recently requested comes first, as the portal's Services list opens.
    Narrow the list with `network`, `status`, `endUser`, `technology`,
    `customerReference`, `plan`, `locationId` or `tag`. They work as the
    portal's filters of the same names do. A value outside its set or its
    form is `422`. It never gives you a wider list instead. `q` searches what
    the portal's search does. That is the product and service references,
    the RADIUS username, the carrier order, the address, your customer
    reference, and the end user's reference and name.

    Send `expand=endUser` to get each service's end user in full, as
    `endUserDetail`, in the same call.

    Each service says whether it is `online` now and when it was
    `lastSeenAt`, so you need not ask `GET /data/radius/{ref}/online` for
    each. `online=true` or `online=false` narrows the list. Both are null
    for a service the carrier's RADIUS authenticates, which `online` never
    matches.

    A connect still in flight is an order (GET /data/orders), not a service.
    It appears here once it is live.

    A service with no request date comes after every service that has one.
    An example is a service taken over from another provider. This holds in
    the default order and in any `sort`. So does any service with no value
    in the field a `sort` names, such as `activatedAt` before it is live.

    Args:
        network (list[GetDataServicesNetworkItem] | Unset):
        status (list[GetDataServicesStatusItem] | Unset):
        expand (list[GetDataServicesExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataServicesSort | Unset):
        technology (list[GetDataServicesTechnologyItem] | Unset):
        customer_reference (str | Unset):  Example: CUST-0042.
        plan (str | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        tag (list[str] | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataServicesNeedsAttention | Unset):
        online (GetDataServicesOnline | Unset):
        end_user (str | Unset):  Example: 100042.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServicesResponse200
     """


    return sync_detailed(
        client=client,
network=network,
status=status,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
technology=technology,
customer_reference=customer_reference,
plan=plan,
location_id=location_id,
tag=tag,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
online=online,
end_user=end_user,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    network: list[GetDataServicesNetworkItem] | Unset = UNSET,
    status: list[GetDataServicesStatusItem] | Unset = UNSET,
    expand: list[GetDataServicesExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataServicesSort | Unset = UNSET,
    technology: list[GetDataServicesTechnologyItem] | Unset = UNSET,
    customer_reference: str | Unset = UNSET,
    plan: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataServicesNeedsAttention | Unset = UNSET,
    online: GetDataServicesOnline | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetDataServicesResponse200]:
    """ List Your Services

     Lists every data service you hold, on NBN and Opticomm, in one shape. The
    most recently requested comes first, as the portal's Services list opens.
    Narrow the list with `network`, `status`, `endUser`, `technology`,
    `customerReference`, `plan`, `locationId` or `tag`. They work as the
    portal's filters of the same names do. A value outside its set or its
    form is `422`. It never gives you a wider list instead. `q` searches what
    the portal's search does. That is the product and service references,
    the RADIUS username, the carrier order, the address, your customer
    reference, and the end user's reference and name.

    Send `expand=endUser` to get each service's end user in full, as
    `endUserDetail`, in the same call.

    Each service says whether it is `online` now and when it was
    `lastSeenAt`, so you need not ask `GET /data/radius/{ref}/online` for
    each. `online=true` or `online=false` narrows the list. Both are null
    for a service the carrier's RADIUS authenticates, which `online` never
    matches.

    A connect still in flight is an order (GET /data/orders), not a service.
    It appears here once it is live.

    A service with no request date comes after every service that has one.
    An example is a service taken over from another provider. This holds in
    the default order and in any `sort`. So does any service with no value
    in the field a `sort` names, such as `activatedAt` before it is live.

    Args:
        network (list[GetDataServicesNetworkItem] | Unset):
        status (list[GetDataServicesStatusItem] | Unset):
        expand (list[GetDataServicesExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataServicesSort | Unset):
        technology (list[GetDataServicesTechnologyItem] | Unset):
        customer_reference (str | Unset):  Example: CUST-0042.
        plan (str | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        tag (list[str] | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataServicesNeedsAttention | Unset):
        online (GetDataServicesOnline | Unset):
        end_user (str | Unset):  Example: 100042.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServicesResponse200]
     """


    kwargs = _get_kwargs(
        network=network,
status=status,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
technology=technology,
customer_reference=customer_reference,
plan=plan,
location_id=location_id,
tag=tag,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
online=online,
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
    network: list[GetDataServicesNetworkItem] | Unset = UNSET,
    status: list[GetDataServicesStatusItem] | Unset = UNSET,
    expand: list[GetDataServicesExpandItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataServicesSort | Unset = UNSET,
    technology: list[GetDataServicesTechnologyItem] | Unset = UNSET,
    customer_reference: str | Unset = UNSET,
    plan: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    tag: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    needs_attention: GetDataServicesNeedsAttention | Unset = UNSET,
    online: GetDataServicesOnline | Unset = UNSET,
    end_user: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetDataServicesResponse200 | None:
    """ List Your Services

     Lists every data service you hold, on NBN and Opticomm, in one shape. The
    most recently requested comes first, as the portal's Services list opens.
    Narrow the list with `network`, `status`, `endUser`, `technology`,
    `customerReference`, `plan`, `locationId` or `tag`. They work as the
    portal's filters of the same names do. A value outside its set or its
    form is `422`. It never gives you a wider list instead. `q` searches what
    the portal's search does. That is the product and service references,
    the RADIUS username, the carrier order, the address, your customer
    reference, and the end user's reference and name.

    Send `expand=endUser` to get each service's end user in full, as
    `endUserDetail`, in the same call.

    Each service says whether it is `online` now and when it was
    `lastSeenAt`, so you need not ask `GET /data/radius/{ref}/online` for
    each. `online=true` or `online=false` narrows the list. Both are null
    for a service the carrier's RADIUS authenticates, which `online` never
    matches.

    A connect still in flight is an order (GET /data/orders), not a service.
    It appears here once it is live.

    A service with no request date comes after every service that has one.
    An example is a service taken over from another provider. This holds in
    the default order and in any `sort`. So does any service with no value
    in the field a `sort` names, such as `activatedAt` before it is live.

    Args:
        network (list[GetDataServicesNetworkItem] | Unset):
        status (list[GetDataServicesStatusItem] | Unset):
        expand (list[GetDataServicesExpandItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataServicesSort | Unset):
        technology (list[GetDataServicesTechnologyItem] | Unset):
        customer_reference (str | Unset):  Example: CUST-0042.
        plan (str | Unset):
        location_id (str | Unset):  Example: LOC000079427928.
        tag (list[str] | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        needs_attention (GetDataServicesNeedsAttention | Unset):
        online (GetDataServicesOnline | Unset):
        end_user (str | Unset):  Example: 100042.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServicesResponse200
     """


    return (await asyncio_detailed(
        client=client,
network=network,
status=status,
expand=expand,
page=page,
per_page=per_page,
sort=sort,
technology=technology,
customer_reference=customer_reference,
plan=plan,
location_id=location_id,
tag=tag,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
needs_attention=needs_attention,
online=online,
end_user=end_user,
brand=brand,

    )).parsed
