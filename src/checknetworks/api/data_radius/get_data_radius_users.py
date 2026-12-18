from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_radius_users_response_200 import GetDataRadiusUsersResponse200
from ...models.get_data_radius_users_sort import check_get_data_radius_users_sort
from ...models.get_data_radius_users_sort import GetDataRadiusUsersSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    realm: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataRadiusUsersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["realm"] = realm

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


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/radius",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataRadiusUsersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataRadiusUsersResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataRadiusUsersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    realm: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataRadiusUsersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetDataRadiusUsersResponse200]:
    """ List Your RADIUS Users

     Lists your active RADIUS users, one row each with its realm, by username.
    The list is paged like every list. `realm` narrows the list to one
    realm. `q` searches the username and the user reference.

    Some services authenticate on their access circuit instead of a login.
    These have no realm, so their `realm` is `null`.

    Args:
        realm (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataRadiusUsersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUsersResponse200]
     """


    kwargs = _get_kwargs(
        realm=realm,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    realm: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataRadiusUsersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetDataRadiusUsersResponse200 | None:
    """ List Your RADIUS Users

     Lists your active RADIUS users, one row each with its realm, by username.
    The list is paged like every list. `realm` narrows the list to one
    realm. `q` searches the username and the user reference.

    Some services authenticate on their access circuit instead of a login.
    These have no realm, so their `realm` is `null`.

    Args:
        realm (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataRadiusUsersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUsersResponse200
     """


    return sync_detailed(
        client=client,
realm=realm,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    realm: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataRadiusUsersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Response[Error | GetDataRadiusUsersResponse200]:
    """ List Your RADIUS Users

     Lists your active RADIUS users, one row each with its realm, by username.
    The list is paged like every list. `realm` narrows the list to one
    realm. `q` searches the username and the user reference.

    Some services authenticate on their access circuit instead of a login.
    These have no realm, so their `realm` is `null`.

    Args:
        realm (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataRadiusUsersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataRadiusUsersResponse200]
     """


    kwargs = _get_kwargs(
        realm=realm,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    realm: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetDataRadiusUsersSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,

) -> Error | GetDataRadiusUsersResponse200 | None:
    """ List Your RADIUS Users

     Lists your active RADIUS users, one row each with its realm, by username.
    The list is paged like every list. `realm` narrows the list to one
    realm. `q` searches the username and the user reference.

    Some services authenticate on their access circuit instead of a login.
    These have no realm, so their `realm` is `null`.

    Args:
        realm (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetDataRadiusUsersSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataRadiusUsersResponse200
     """


    return (await asyncio_detailed(
        client=client,
realm=realm,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,

    )).parsed
