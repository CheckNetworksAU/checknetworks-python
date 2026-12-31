from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_watches_response_200 import ListWatchesResponse200
from ...models.list_watches_sort import check_list_watches_sort
from ...models.list_watches_sort import ListWatchesSort
from ...models.list_watches_status_item import check_list_watches_status_item
from ...models.list_watches_status_item import ListWatchesStatusItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: list[ListWatchesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListWatchesSort | Unset = UNSET,
    q: str | Unset = UNSET,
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

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/watch",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListWatchesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListWatchesResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListWatchesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ListWatchesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListWatchesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListWatchesResponse200]:
    """ List Watches

     >**Required Scope(s):** watch:read

    Everything your account is currently watching.

    We keep a removed watch as a `disabled` record rather than delete it.
    The list leaves them out by default. Pass `status=disabled` for them
    alone, or `status=all` for both. The list is newest first. `q` searches
    the reference and its type.

    Args:
        status (list[ListWatchesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListWatchesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWatchesResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
per_page=per_page,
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
    status: list[ListWatchesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListWatchesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListWatchesResponse200 | None:
    """ List Watches

     >**Required Scope(s):** watch:read

    Everything your account is currently watching.

    We keep a removed watch as a `disabled` record rather than delete it.
    The list leaves them out by default. Pass `status=disabled` for them
    alone, or `status=all` for both. The list is newest first. `q` searches
    the reference and its type.

    Args:
        status (list[ListWatchesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListWatchesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWatchesResponse200
     """


    return sync_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,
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
    status: list[ListWatchesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListWatchesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListWatchesResponse200]:
    """ List Watches

     >**Required Scope(s):** watch:read

    Everything your account is currently watching.

    We keep a removed watch as a `disabled` record rather than delete it.
    The list leaves them out by default. Pass `status=disabled` for them
    alone, or `status=all` for both. The list is newest first. `q` searches
    the reference and its type.

    Args:
        status (list[ListWatchesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListWatchesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListWatchesResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
per_page=per_page,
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
    status: list[ListWatchesStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListWatchesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListWatchesResponse200 | None:
    """ List Watches

     >**Required Scope(s):** watch:read

    Everything your account is currently watching.

    We keep a removed watch as a `disabled` record rather than delete it.
    The list leaves them out by default. Pass `status=disabled` for them
    alone, or `status=all` for both. The list is newest first. `q` searches
    the reference and its type.

    Args:
        status (list[ListWatchesStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListWatchesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListWatchesResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
