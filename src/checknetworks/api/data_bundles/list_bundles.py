from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_bundles_response_200 import ListBundlesResponse200
from ...models.list_bundles_sort import check_list_bundles_sort
from ...models.list_bundles_sort import ListBundlesSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    sort: ListBundlesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["updatedSince"] = updated_since

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/bundles",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListBundlesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListBundlesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListBundlesResponse200]:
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
    sort: ListBundlesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListBundlesResponse200]:
    """ List your bundles

     >**Required Scope(s):** data:read

    Your bundles, newest first, each with its items in order. `q` searches
    the reference and title.

    Args:
        q (str | Unset):
        sort (ListBundlesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBundlesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
page=page,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    sort: ListBundlesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListBundlesResponse200 | None:
    """ List your bundles

     >**Required Scope(s):** data:read

    Your bundles, newest first, each with its items in order. `q` searches
    the reference and title.

    Args:
        q (str | Unset):
        sort (ListBundlesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBundlesResponse200
     """


    return sync_detailed(
        client=client,
q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    sort: ListBundlesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListBundlesResponse200]:
    """ List your bundles

     >**Required Scope(s):** data:read

    Your bundles, newest first, each with its items in order. `q` searches
    the reference and title.

    Args:
        q (str | Unset):
        sort (ListBundlesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBundlesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
page=page,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    sort: ListBundlesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListBundlesResponse200 | None:
    """ List your bundles

     >**Required Scope(s):** data:read

    Your bundles, newest first, each with its items in order. `q` searches
    the reference and title.

    Args:
        q (str | Unset):
        sort (ListBundlesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBundlesResponse200
     """


    return (await asyncio_detailed(
        client=client,
q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
