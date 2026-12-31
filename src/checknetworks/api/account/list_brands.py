from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_brands_response_200 import ListBrandsResponse200
from ...models.list_brands_status_item import check_list_brands_status_item
from ...models.list_brands_status_item import ListBrandsStatusItem
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: list[ListBrandsStatusItem] | Unset = UNSET,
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

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/brands",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListBrandsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListBrandsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListBrandsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ListBrandsStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListBrandsResponse200]:
    """ List Your Brands

     >**Required Scope(s):** none; any valid token

    Lists the brands you sell under, oldest first. A key for one brand sees
    only its own.

    A brand's `id` is what `brand` takes and returns everywhere else.

    Args:
        status (list[ListBrandsStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBrandsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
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
    status: list[ListBrandsStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListBrandsResponse200 | None:
    """ List Your Brands

     >**Required Scope(s):** none; any valid token

    Lists the brands you sell under, oldest first. A key for one brand sees
    only its own.

    A brand's `id` is what `brand` takes and returns everywhere else.

    Args:
        status (list[ListBrandsStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBrandsResponse200
     """


    return sync_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ListBrandsStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListBrandsResponse200]:
    """ List Your Brands

     >**Required Scope(s):** none; any valid token

    Lists the brands you sell under, oldest first. A key for one brand sees
    only its own.

    A brand's `id` is what `brand` takes and returns everywhere else.

    Args:
        status (list[ListBrandsStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBrandsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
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
    status: list[ListBrandsStatusItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListBrandsResponse200 | None:
    """ List Your Brands

     >**Required Scope(s):** none; any valid token

    Lists the brands you sell under, oldest first. A key for one brand sees
    only its own.

    A brand's `id` is what `brand` takes and returns everywhere else.

    Args:
        status (list[ListBrandsStatusItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBrandsResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
page=page,
per_page=per_page,

    )).parsed
