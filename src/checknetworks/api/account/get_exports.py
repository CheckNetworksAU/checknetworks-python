from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_exports_response_200 import GetExportsResponse200
from ...models.get_exports_sort import check_get_exports_sort
from ...models.get_exports_sort import GetExportsSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    state: str | Unset = UNSET,
    sort: GetExportsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["state"] = state

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/exports",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetExportsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetExportsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetExportsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    state: str | Unset = UNSET,
    sort: GetExportsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetExportsResponse200]:
    """ List Exports

     >**Required Scope(s):** the read scope of each type listed (`voice:read`, `sms:read`,
    `billing:read`, `data:read`); at least one

    The account's background exports from the last 14 days, newest first. It
    lists only the types the key may read. Without `voice:read`, no `cdrs`
    exports are listed, and so on. A ready export carries a fresh
    `downloadUrl`.

    Args:
        state (str | Unset):  Example: ready.
        sort (GetExportsSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExportsResponse200]
     """


    kwargs = _get_kwargs(
        state=state,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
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
    state: str | Unset = UNSET,
    sort: GetExportsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetExportsResponse200 | None:
    """ List Exports

     >**Required Scope(s):** the read scope of each type listed (`voice:read`, `sms:read`,
    `billing:read`, `data:read`); at least one

    The account's background exports from the last 14 days, newest first. It
    lists only the types the key may read. Without `voice:read`, no `cdrs`
    exports are listed, and so on. A ready export carries a fresh
    `downloadUrl`.

    Args:
        state (str | Unset):  Example: ready.
        sort (GetExportsSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExportsResponse200
     """


    return sync_detailed(
        client=client,
state=state,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    state: str | Unset = UNSET,
    sort: GetExportsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetExportsResponse200]:
    """ List Exports

     >**Required Scope(s):** the read scope of each type listed (`voice:read`, `sms:read`,
    `billing:read`, `data:read`); at least one

    The account's background exports from the last 14 days, newest first. It
    lists only the types the key may read. Without `voice:read`, no `cdrs`
    exports are listed, and so on. A ready export carries a fresh
    `downloadUrl`.

    Args:
        state (str | Unset):  Example: ready.
        sort (GetExportsSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetExportsResponse200]
     """


    kwargs = _get_kwargs(
        state=state,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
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
    state: str | Unset = UNSET,
    sort: GetExportsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetExportsResponse200 | None:
    """ List Exports

     >**Required Scope(s):** the read scope of each type listed (`voice:read`, `sms:read`,
    `billing:read`, `data:read`); at least one

    The account's background exports from the last 14 days, newest first. It
    lists only the types the key may read. Without `voice:read`, no `cdrs`
    exports are listed, and so on. A ready export carries a fresh
    `downloadUrl`.

    Args:
        state (str | Unset):  Example: ready.
        sort (GetExportsSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetExportsResponse200
     """


    return (await asyncio_detailed(
        client=client,
state=state,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
