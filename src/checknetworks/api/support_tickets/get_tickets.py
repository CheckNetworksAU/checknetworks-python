from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_tickets_is_complaint import check_get_tickets_is_complaint
from ...models.get_tickets_is_complaint import GetTicketsIsComplaint
from ...models.get_tickets_response_200 import GetTicketsResponse200
from ...models.get_tickets_sort import check_get_tickets_sort
from ...models.get_tickets_sort import GetTicketsSort
from ...models.get_tickets_status_item import check_get_tickets_status_item
from ...models.get_tickets_status_item import GetTicketsStatusItem
from ...models.ticket_category import check_ticket_category
from ...models.ticket_category import TicketCategory
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: list[GetTicketsStatusItem] | Unset = UNSET,
    category: list[TicketCategory] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    partner: str | Unset = UNSET,
    is_complaint: GetTicketsIsComplaint | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetTicketsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_category: list[str] | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = []
        for category_item_data in category:
            category_item: str = category_item_data
            json_category.append(category_item)


    params["category"] = json_category

    params["endUser"] = end_user

    params["partner"] = partner

    json_is_complaint: str | Unset = UNSET
    if not isinstance(is_complaint, Unset):
        json_is_complaint = is_complaint

    params["isComplaint"] = json_is_complaint

    params["page"] = page

    params["perPage"] = per_page

    params["cursor"] = cursor

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["externalRef"] = external_ref

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tickets",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetTicketsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetTicketsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetTicketsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[GetTicketsStatusItem] | Unset = UNSET,
    category: list[TicketCategory] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    partner: str | Unset = UNSET,
    is_complaint: GetTicketsIsComplaint | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetTicketsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetTicketsResponse200]:
    """ List Support Tickets

     Lists your account's support tickets, newest first. `sort=-lastActivityAt`
    gives the portal's order, most recent activity first.

    To walk every ticket while new ones are raised, follow `nextCursor`. Pass
    it back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `nextCursor` and `results` only. `q` searches the reference and subject.
    `createdFrom` and `createdTo` bound the list by when tickets were raised.
    `GET /tickets/summary` gives the figures over a range.

    Args:
        status (list[GetTicketsStatusItem] | Unset):
        category (list[TicketCategory] | Unset):
        end_user (str | Unset):  Example: 100042.
        partner (str | Unset):  Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
        is_complaint (GetTicketsIsComplaint | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetTicketsSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
category=category,
end_user=end_user,
partner=partner,
is_complaint=is_complaint,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
external_ref=external_ref,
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
    status: list[GetTicketsStatusItem] | Unset = UNSET,
    category: list[TicketCategory] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    partner: str | Unset = UNSET,
    is_complaint: GetTicketsIsComplaint | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetTicketsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetTicketsResponse200 | None:
    """ List Support Tickets

     Lists your account's support tickets, newest first. `sort=-lastActivityAt`
    gives the portal's order, most recent activity first.

    To walk every ticket while new ones are raised, follow `nextCursor`. Pass
    it back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `nextCursor` and `results` only. `q` searches the reference and subject.
    `createdFrom` and `createdTo` bound the list by when tickets were raised.
    `GET /tickets/summary` gives the figures over a range.

    Args:
        status (list[GetTicketsStatusItem] | Unset):
        category (list[TicketCategory] | Unset):
        end_user (str | Unset):  Example: 100042.
        partner (str | Unset):  Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
        is_complaint (GetTicketsIsComplaint | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetTicketsSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketsResponse200
     """


    return sync_detailed(
        client=client,
status=status,
category=category,
end_user=end_user,
partner=partner,
is_complaint=is_complaint,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: list[GetTicketsStatusItem] | Unset = UNSET,
    category: list[TicketCategory] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    partner: str | Unset = UNSET,
    is_complaint: GetTicketsIsComplaint | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetTicketsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetTicketsResponse200]:
    """ List Support Tickets

     Lists your account's support tickets, newest first. `sort=-lastActivityAt`
    gives the portal's order, most recent activity first.

    To walk every ticket while new ones are raised, follow `nextCursor`. Pass
    it back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `nextCursor` and `results` only. `q` searches the reference and subject.
    `createdFrom` and `createdTo` bound the list by when tickets were raised.
    `GET /tickets/summary` gives the figures over a range.

    Args:
        status (list[GetTicketsStatusItem] | Unset):
        category (list[TicketCategory] | Unset):
        end_user (str | Unset):  Example: 100042.
        partner (str | Unset):  Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
        is_complaint (GetTicketsIsComplaint | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetTicketsSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTicketsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
category=category,
end_user=end_user,
partner=partner,
is_complaint=is_complaint,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
external_ref=external_ref,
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
    status: list[GetTicketsStatusItem] | Unset = UNSET,
    category: list[TicketCategory] | Unset = UNSET,
    end_user: str | Unset = UNSET,
    partner: str | Unset = UNSET,
    is_complaint: GetTicketsIsComplaint | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    cursor: str | Unset = UNSET,
    sort: GetTicketsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetTicketsResponse200 | None:
    """ List Support Tickets

     Lists your account's support tickets, newest first. `sort=-lastActivityAt`
    gives the portal's order, most recent activity first.

    To walk every ticket while new ones are raised, follow `nextCursor`. Pass
    it back as `cursor` until it is `null`. A cursor page carries `perPage`,
    `nextCursor` and `results` only. `q` searches the reference and subject.
    `createdFrom` and `createdTo` bound the list by when tickets were raised.
    `GET /tickets/summary` gives the figures over a range.

    Args:
        status (list[GetTicketsStatusItem] | Unset):
        category (list[TicketCategory] | Unset):
        end_user (str | Unset):  Example: 100042.
        partner (str | Unset):  Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
        is_complaint (GetTicketsIsComplaint | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        cursor (str | Unset):
        sort (GetTicketsSort | Unset):
        q (str | Unset):
        external_ref (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTicketsResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
category=category,
end_user=end_user,
partner=partner,
is_complaint=is_complaint,
page=page,
per_page=per_page,
cursor=cursor,
sort=sort,
q=q,
external_ref=external_ref,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
