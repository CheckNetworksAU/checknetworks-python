from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_quotes_direction import check_list_quotes_direction
from ...models.list_quotes_direction import ListQuotesDirection
from ...models.list_quotes_response_200 import ListQuotesResponse200
from ...models.list_quotes_sort import check_list_quotes_sort
from ...models.list_quotes_sort import ListQuotesSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    poi: str | Unset = UNSET,
    build_category: str | Unset = UNSET,
    sort: ListQuotesSort | Unset = 'expiry',
    direction: ListQuotesDirection | Unset = 'asc',
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["poi"] = poi

    params["buildCategory"] = build_category

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/quotes",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListQuotesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListQuotesResponse200.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListQuotesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    poi: str | Unset = UNSET,
    build_category: str | Unset = UNSET,
    sort: ListQuotesSort | Unset = 'expiry',
    direction: ListQuotesDirection | Unset = 'asc',
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListQuotesResponse200]:
    """ List your in-date EE FBC Quotes

     >**Required Scope(s):** data:read

    Lists the Enterprise Ethernet Fibre Build Contribution quotes attributed to
    your account that are still in date. These are the quotes you requested,
    and any our staff attributed to you. A build cost belongs to the location.
    So a quote someone else requested for the same location is listed only once
    it is attributed to you.

    Expired quotes are not listed. Request a new one with `POST /nbn/quotes`.
    An account with no in-date quote gets an empty list.

    You can search, filter and sort the list as the portal's NBN Quotes page
    does. The same choice gives the same quotes in the same order. The order is
    soonest to expire first, unless you ask for another. The quote id breaks
    every tie, so the order is stable between pages. The list is paged by
    `page` and `perPage`, like every list of your own records.

    The search, filters, sort and paging are ours, not the carrier's. The
    carrier has no list of quotes. This list is our own register of your
    quotes, not a relay.

    Args:
        q (str | Unset):
        poi (str | Unset):
        build_category (str | Unset):
        sort (ListQuotesSort | Unset):  Default: 'expiry'.
        direction (ListQuotesDirection | Unset):  Default: 'asc'.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListQuotesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
poi=poi,
build_category=build_category,
sort=sort,
direction=direction,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    poi: str | Unset = UNSET,
    build_category: str | Unset = UNSET,
    sort: ListQuotesSort | Unset = 'expiry',
    direction: ListQuotesDirection | Unset = 'asc',
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListQuotesResponse200 | None:
    """ List your in-date EE FBC Quotes

     >**Required Scope(s):** data:read

    Lists the Enterprise Ethernet Fibre Build Contribution quotes attributed to
    your account that are still in date. These are the quotes you requested,
    and any our staff attributed to you. A build cost belongs to the location.
    So a quote someone else requested for the same location is listed only once
    it is attributed to you.

    Expired quotes are not listed. Request a new one with `POST /nbn/quotes`.
    An account with no in-date quote gets an empty list.

    You can search, filter and sort the list as the portal's NBN Quotes page
    does. The same choice gives the same quotes in the same order. The order is
    soonest to expire first, unless you ask for another. The quote id breaks
    every tie, so the order is stable between pages. The list is paged by
    `page` and `perPage`, like every list of your own records.

    The search, filters, sort and paging are ours, not the carrier's. The
    carrier has no list of quotes. This list is our own register of your
    quotes, not a relay.

    Args:
        q (str | Unset):
        poi (str | Unset):
        build_category (str | Unset):
        sort (ListQuotesSort | Unset):  Default: 'expiry'.
        direction (ListQuotesDirection | Unset):  Default: 'asc'.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListQuotesResponse200
     """


    return sync_detailed(
        client=client,
q=q,
poi=poi,
build_category=build_category,
sort=sort,
direction=direction,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    poi: str | Unset = UNSET,
    build_category: str | Unset = UNSET,
    sort: ListQuotesSort | Unset = 'expiry',
    direction: ListQuotesDirection | Unset = 'asc',
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListQuotesResponse200]:
    """ List your in-date EE FBC Quotes

     >**Required Scope(s):** data:read

    Lists the Enterprise Ethernet Fibre Build Contribution quotes attributed to
    your account that are still in date. These are the quotes you requested,
    and any our staff attributed to you. A build cost belongs to the location.
    So a quote someone else requested for the same location is listed only once
    it is attributed to you.

    Expired quotes are not listed. Request a new one with `POST /nbn/quotes`.
    An account with no in-date quote gets an empty list.

    You can search, filter and sort the list as the portal's NBN Quotes page
    does. The same choice gives the same quotes in the same order. The order is
    soonest to expire first, unless you ask for another. The quote id breaks
    every tie, so the order is stable between pages. The list is paged by
    `page` and `perPage`, like every list of your own records.

    The search, filters, sort and paging are ours, not the carrier's. The
    carrier has no list of quotes. This list is our own register of your
    quotes, not a relay.

    Args:
        q (str | Unset):
        poi (str | Unset):
        build_category (str | Unset):
        sort (ListQuotesSort | Unset):  Default: 'expiry'.
        direction (ListQuotesDirection | Unset):  Default: 'asc'.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListQuotesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
poi=poi,
build_category=build_category,
sort=sort,
direction=direction,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    poi: str | Unset = UNSET,
    build_category: str | Unset = UNSET,
    sort: ListQuotesSort | Unset = 'expiry',
    direction: ListQuotesDirection | Unset = 'asc',
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListQuotesResponse200 | None:
    """ List your in-date EE FBC Quotes

     >**Required Scope(s):** data:read

    Lists the Enterprise Ethernet Fibre Build Contribution quotes attributed to
    your account that are still in date. These are the quotes you requested,
    and any our staff attributed to you. A build cost belongs to the location.
    So a quote someone else requested for the same location is listed only once
    it is attributed to you.

    Expired quotes are not listed. Request a new one with `POST /nbn/quotes`.
    An account with no in-date quote gets an empty list.

    You can search, filter and sort the list as the portal's NBN Quotes page
    does. The same choice gives the same quotes in the same order. The order is
    soonest to expire first, unless you ask for another. The quote id breaks
    every tie, so the order is stable between pages. The list is paged by
    `page` and `perPage`, like every list of your own records.

    The search, filters, sort and paging are ours, not the carrier's. The
    carrier has no list of quotes. This list is our own register of your
    quotes, not a relay.

    Args:
        q (str | Unset):
        poi (str | Unset):
        build_category (str | Unset):
        sort (ListQuotesSort | Unset):  Default: 'expiry'.
        direction (ListQuotesDirection | Unset):  Default: 'asc'.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListQuotesResponse200
     """


    return (await asyncio_detailed(
        client=client,
q=q,
poi=poi,
build_category=build_category,
sort=sort,
direction=direction,
page=page,
per_page=per_page,

    )).parsed
