from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_data_sq_batches_response_200 import ListDataSqBatchesResponse200
from ...models.list_data_sq_batches_sort import check_list_data_sq_batches_sort
from ...models.list_data_sq_batches_sort import ListDataSqBatchesSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    sort: ListDataSqBatchesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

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


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/sq/batches",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListDataSqBatchesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListDataSqBatchesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListDataSqBatchesResponse200]:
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
    sort: ListDataSqBatchesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDataSqBatchesResponse200]:
    """ List your qualification batches

     >**Required Scope(s):** data:read

    Lists your qualification batches, newest first. That includes the ones
    you sent here and the ones you uploaded on the portal's Batch
    Qualification page. `q` searches the batch's reference. Each batch's rows
    are on `GET /data/sq/batches/{id}`.

    Args:
        q (str | Unset):
        sort (ListDataSqBatchesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataSqBatchesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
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
    sort: ListDataSqBatchesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDataSqBatchesResponse200 | None:
    """ List your qualification batches

     >**Required Scope(s):** data:read

    Lists your qualification batches, newest first. That includes the ones
    you sent here and the ones you uploaded on the portal's Batch
    Qualification page. `q` searches the batch's reference. Each batch's rows
    are on `GET /data/sq/batches/{id}`.

    Args:
        q (str | Unset):
        sort (ListDataSqBatchesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataSqBatchesResponse200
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

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    sort: ListDataSqBatchesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDataSqBatchesResponse200]:
    """ List your qualification batches

     >**Required Scope(s):** data:read

    Lists your qualification batches, newest first. That includes the ones
    you sent here and the ones you uploaded on the portal's Batch
    Qualification page. `q` searches the batch's reference. Each batch's rows
    are on `GET /data/sq/batches/{id}`.

    Args:
        q (str | Unset):
        sort (ListDataSqBatchesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDataSqBatchesResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
sort=sort,
created_from=created_from,
created_to=created_to,
updated_since=updated_since,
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
    sort: ListDataSqBatchesSort | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDataSqBatchesResponse200 | None:
    """ List your qualification batches

     >**Required Scope(s):** data:read

    Lists your qualification batches, newest first. That includes the ones
    you sent here and the ones you uploaded on the portal's Batch
    Qualification page. `q` searches the batch's reference. Each batch's rows
    are on `GET /data/sq/batches/{id}`.

    Args:
        q (str | Unset):
        sort (ListDataSqBatchesSort | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        updated_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDataSqBatchesResponse200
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

    )).parsed
