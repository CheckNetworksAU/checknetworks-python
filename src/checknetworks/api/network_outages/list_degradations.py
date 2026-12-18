from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_degradations_response_200 import ListDegradationsResponse200
from ...models.list_degradations_sort import check_list_degradations_sort
from ...models.list_degradations_sort import ListDegradationsSort
from ...models.list_degradations_status_item import check_list_degradations_status_item
from ...models.list_degradations_status_item import ListDegradationsStatusItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: list[ListDegradationsStatusItem] | Unset = UNSET,
    poi: list[str] | Unset = UNSET,
    sort: ListDegradationsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_poi: list[str] | Unset = UNSET
    if not isinstance(poi, Unset):
        json_poi = poi


    params["poi"] = json_poi

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/degradations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListDegradationsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListDegradationsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListDegradationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ListDegradationsStatusItem] | Unset = UNSET,
    poi: list[str] | Unset = UNSET,
    sort: ListDegradationsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDegradationsResponse200]:
    """ List Degradations at your POIs

     >**Required Scope(s):** data:read

    The Potential Service Degradations at the points of interconnect where
    you have a live data service. Our link at the POI is near capacity and
    the extra capacity is delayed, so services there may be slower at peak.
    They are not down, and it is not an outage. This is the same matching
    that decides who is sent the notice emails and the `degradation.*`
    webhook events, so you can read the current state after a missed event
    or a restart without walking every service.

    A resolved one is listed for 30 days after it closed, to you if we told
    you of it or you have a live data service at its POIs, so you see one
    close even after your services there have gone.

    Open ones only by default, newest first. The list is paged like every
    list, with `total`, `page`, `perPage` and `results`. Every time is UTC.
    `q` searches the reference and title.

    To see them at one service, use `GET /data/services/{ref}/incidents`.

    Args:
        status (list[ListDegradationsStatusItem] | Unset):
        poi (list[str] | Unset):
        sort (ListDegradationsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDegradationsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
poi=poi,
sort=sort,
q=q,
updated_since=updated_since,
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
    status: list[ListDegradationsStatusItem] | Unset = UNSET,
    poi: list[str] | Unset = UNSET,
    sort: ListDegradationsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDegradationsResponse200 | None:
    """ List Degradations at your POIs

     >**Required Scope(s):** data:read

    The Potential Service Degradations at the points of interconnect where
    you have a live data service. Our link at the POI is near capacity and
    the extra capacity is delayed, so services there may be slower at peak.
    They are not down, and it is not an outage. This is the same matching
    that decides who is sent the notice emails and the `degradation.*`
    webhook events, so you can read the current state after a missed event
    or a restart without walking every service.

    A resolved one is listed for 30 days after it closed, to you if we told
    you of it or you have a live data service at its POIs, so you see one
    close even after your services there have gone.

    Open ones only by default, newest first. The list is paged like every
    list, with `total`, `page`, `perPage` and `results`. Every time is UTC.
    `q` searches the reference and title.

    To see them at one service, use `GET /data/services/{ref}/incidents`.

    Args:
        status (list[ListDegradationsStatusItem] | Unset):
        poi (list[str] | Unset):
        sort (ListDegradationsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDegradationsResponse200
     """


    return sync_detailed(
        client=client,
status=status,
poi=poi,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ListDegradationsStatusItem] | Unset = UNSET,
    poi: list[str] | Unset = UNSET,
    sort: ListDegradationsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListDegradationsResponse200]:
    """ List Degradations at your POIs

     >**Required Scope(s):** data:read

    The Potential Service Degradations at the points of interconnect where
    you have a live data service. Our link at the POI is near capacity and
    the extra capacity is delayed, so services there may be slower at peak.
    They are not down, and it is not an outage. This is the same matching
    that decides who is sent the notice emails and the `degradation.*`
    webhook events, so you can read the current state after a missed event
    or a restart without walking every service.

    A resolved one is listed for 30 days after it closed, to you if we told
    you of it or you have a live data service at its POIs, so you see one
    close even after your services there have gone.

    Open ones only by default, newest first. The list is paged like every
    list, with `total`, `page`, `perPage` and `results`. Every time is UTC.
    `q` searches the reference and title.

    To see them at one service, use `GET /data/services/{ref}/incidents`.

    Args:
        status (list[ListDegradationsStatusItem] | Unset):
        poi (list[str] | Unset):
        sort (ListDegradationsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDegradationsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
poi=poi,
sort=sort,
q=q,
updated_since=updated_since,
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
    status: list[ListDegradationsStatusItem] | Unset = UNSET,
    poi: list[str] | Unset = UNSET,
    sort: ListDegradationsSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListDegradationsResponse200 | None:
    """ List Degradations at your POIs

     >**Required Scope(s):** data:read

    The Potential Service Degradations at the points of interconnect where
    you have a live data service. Our link at the POI is near capacity and
    the extra capacity is delayed, so services there may be slower at peak.
    They are not down, and it is not an outage. This is the same matching
    that decides who is sent the notice emails and the `degradation.*`
    webhook events, so you can read the current state after a missed event
    or a restart without walking every service.

    A resolved one is listed for 30 days after it closed, to you if we told
    you of it or you have a live data service at its POIs, so you see one
    close even after your services there have gone.

    Open ones only by default, newest first. The list is paged like every
    list, with `total`, `page`, `perPage` and `results`. Every time is UTC.
    `q` searches the reference and title.

    To see them at one service, use `GET /data/services/{ref}/incidents`.

    Args:
        status (list[ListDegradationsStatusItem] | Unset):
        poi (list[str] | Unset):
        sort (ListDegradationsSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDegradationsResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
poi=poi,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
page=page,
per_page=per_page,

    )).parsed
