from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_booked_changes_response_200 import GetAccountBookedChangesResponse200
from ...models.get_account_booked_changes_sort import check_get_account_booked_changes_sort
from ...models.get_account_booked_changes_sort import GetAccountBookedChangesSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    kind: str | Unset = UNSET,
    sort: GetAccountBookedChangesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["kind"] = kind

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/booked-changes",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountBookedChangesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountBookedChangesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountBookedChangesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    kind: str | Unset = UNSET,
    sort: GetAccountBookedChangesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetAccountBookedChangesResponse200]:
    """ List Booked Changes

     >**Required Scope(s):** `data:read` for disconnects, `voice:read` for plan changes; at least one

    Returns every change booked on your account for a later date, in one list,
    soonest first. That covers a data service disconnect booked for a later
    day, and a trunk plan or channel change waiting for the start of the next
    billing cycle. You can cancel each with `DELETE /account/booked-changes/{id}`
    before its date. A change that has taken effect, been cancelled or failed
    on its date is no longer listed. `bookedChange.applied`,
    `bookedChange.cancelled` and `bookedChange.failed` say when that happens.

    A key lists only the kinds it may read. Without `voice:read` there are no
    plan changes, and without `data:read` there are no disconnects. Asking for
    a `kind` the key may not read is a `403`. The same change shows on the data
    service and the trunk reads, as their `bookedChange`.

    Args:
        kind (str | Unset):  Example: planChange.
        sort (GetAccountBookedChangesSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountBookedChangesResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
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
    kind: str | Unset = UNSET,
    sort: GetAccountBookedChangesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetAccountBookedChangesResponse200 | None:
    """ List Booked Changes

     >**Required Scope(s):** `data:read` for disconnects, `voice:read` for plan changes; at least one

    Returns every change booked on your account for a later date, in one list,
    soonest first. That covers a data service disconnect booked for a later
    day, and a trunk plan or channel change waiting for the start of the next
    billing cycle. You can cancel each with `DELETE /account/booked-changes/{id}`
    before its date. A change that has taken effect, been cancelled or failed
    on its date is no longer listed. `bookedChange.applied`,
    `bookedChange.cancelled` and `bookedChange.failed` say when that happens.

    A key lists only the kinds it may read. Without `voice:read` there are no
    plan changes, and without `data:read` there are no disconnects. Asking for
    a `kind` the key may not read is a `403`. The same change shows on the data
    service and the trunk reads, as their `bookedChange`.

    Args:
        kind (str | Unset):  Example: planChange.
        sort (GetAccountBookedChangesSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountBookedChangesResponse200
     """


    return sync_detailed(
        client=client,
kind=kind,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    kind: str | Unset = UNSET,
    sort: GetAccountBookedChangesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | GetAccountBookedChangesResponse200]:
    """ List Booked Changes

     >**Required Scope(s):** `data:read` for disconnects, `voice:read` for plan changes; at least one

    Returns every change booked on your account for a later date, in one list,
    soonest first. That covers a data service disconnect booked for a later
    day, and a trunk plan or channel change waiting for the start of the next
    billing cycle. You can cancel each with `DELETE /account/booked-changes/{id}`
    before its date. A change that has taken effect, been cancelled or failed
    on its date is no longer listed. `bookedChange.applied`,
    `bookedChange.cancelled` and `bookedChange.failed` say when that happens.

    A key lists only the kinds it may read. Without `voice:read` there are no
    plan changes, and without `data:read` there are no disconnects. Asking for
    a `kind` the key may not read is a `403`. The same change shows on the data
    service and the trunk reads, as their `bookedChange`.

    Args:
        kind (str | Unset):  Example: planChange.
        sort (GetAccountBookedChangesSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountBookedChangesResponse200]
     """


    kwargs = _get_kwargs(
        kind=kind,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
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
    kind: str | Unset = UNSET,
    sort: GetAccountBookedChangesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | GetAccountBookedChangesResponse200 | None:
    """ List Booked Changes

     >**Required Scope(s):** `data:read` for disconnects, `voice:read` for plan changes; at least one

    Returns every change booked on your account for a later date, in one list,
    soonest first. That covers a data service disconnect booked for a later
    day, and a trunk plan or channel change waiting for the start of the next
    billing cycle. You can cancel each with `DELETE /account/booked-changes/{id}`
    before its date. A change that has taken effect, been cancelled or failed
    on its date is no longer listed. `bookedChange.applied`,
    `bookedChange.cancelled` and `bookedChange.failed` say when that happens.

    A key lists only the kinds it may read. Without `voice:read` there are no
    plan changes, and without `data:read` there are no disconnects. Asking for
    a `kind` the key may not read is a `403`. The same change shows on the data
    service and the trunk reads, as their `bookedChange`.

    Args:
        kind (str | Unset):  Example: planChange.
        sort (GetAccountBookedChangesSort | Unset):
        q (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountBookedChangesResponse200
     """


    return (await asyncio_detailed(
        client=client,
kind=kind,
sort=sort,
q=q,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,

    )).parsed
