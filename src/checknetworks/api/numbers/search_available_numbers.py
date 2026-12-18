from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.search_available_numbers_block_size import check_search_available_numbers_block_size
from ...models.search_available_numbers_block_size import SearchAvailableNumbersBlockSize
from ...models.search_available_numbers_response_200 import SearchAvailableNumbersResponse200
from ...models.search_available_numbers_type import check_search_available_numbers_type
from ...models.search_available_numbers_type import SearchAvailableNumbersType
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    type_: SearchAvailableNumbersType,
    szu: str | Unset = UNSET,
    block_size: SearchAvailableNumbersBlockSize | Unset = 1,
    bundle: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_type_: str = type_
    params["type"] = json_type_

    params["szu"] = szu

    json_block_size: int | Unset = UNSET
    if not isinstance(block_size, Unset):
        json_block_size = block_size

    params["blockSize"] = json_block_size

    json_bundle: str | Unset = UNSET
    if not isinstance(bundle, Unset):
        json_bundle = str(bundle)
    params["bundle"] = json_bundle


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/numbers/available",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SearchAvailableNumbersResponse200 | None:
    if response.status_code == 200:
        response_200 = SearchAvailableNumbersResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SearchAvailableNumbersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    type_: SearchAvailableNumbersType,
    szu: str | Unset = UNSET,
    block_size: SearchAvailableNumbersBlockSize | Unset = 1,
    bundle: UUID | Unset = UNSET,

) -> Response[Error | SearchAvailableNumbersResponse200]:
    """ Search Available Numbers

     >**Required Scope(s):** voice:read

    Returns up to five numbers you can order now. For a block, it returns the
    block you would get. Each comes with its monthly and setup price per
    number, as the portal's Order Numbers page shows them. Our own stock comes
    first. If we hold none for an Australian geographic number, you get an
    `offer` instead. It reserves nothing until you order it with its
    `offerId`. An offer is never made inside a bundle.

    To reserve a single number of ours, hold it with `POST /numbers/holds`,
    then order it.

    Args:
        type_ (SearchAvailableNumbersType):
        szu (str | Unset):  Example: Brisbane.
        block_size (SearchAvailableNumbersBlockSize | Unset):  Default: 1.
        bundle (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchAvailableNumbersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
szu=szu,
block_size=block_size,
bundle=bundle,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    type_: SearchAvailableNumbersType,
    szu: str | Unset = UNSET,
    block_size: SearchAvailableNumbersBlockSize | Unset = 1,
    bundle: UUID | Unset = UNSET,

) -> Error | SearchAvailableNumbersResponse200 | None:
    """ Search Available Numbers

     >**Required Scope(s):** voice:read

    Returns up to five numbers you can order now. For a block, it returns the
    block you would get. Each comes with its monthly and setup price per
    number, as the portal's Order Numbers page shows them. Our own stock comes
    first. If we hold none for an Australian geographic number, you get an
    `offer` instead. It reserves nothing until you order it with its
    `offerId`. An offer is never made inside a bundle.

    To reserve a single number of ours, hold it with `POST /numbers/holds`,
    then order it.

    Args:
        type_ (SearchAvailableNumbersType):
        szu (str | Unset):  Example: Brisbane.
        block_size (SearchAvailableNumbersBlockSize | Unset):  Default: 1.
        bundle (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchAvailableNumbersResponse200
     """


    return sync_detailed(
        client=client,
type_=type_,
szu=szu,
block_size=block_size,
bundle=bundle,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    type_: SearchAvailableNumbersType,
    szu: str | Unset = UNSET,
    block_size: SearchAvailableNumbersBlockSize | Unset = 1,
    bundle: UUID | Unset = UNSET,

) -> Response[Error | SearchAvailableNumbersResponse200]:
    """ Search Available Numbers

     >**Required Scope(s):** voice:read

    Returns up to five numbers you can order now. For a block, it returns the
    block you would get. Each comes with its monthly and setup price per
    number, as the portal's Order Numbers page shows them. Our own stock comes
    first. If we hold none for an Australian geographic number, you get an
    `offer` instead. It reserves nothing until you order it with its
    `offerId`. An offer is never made inside a bundle.

    To reserve a single number of ours, hold it with `POST /numbers/holds`,
    then order it.

    Args:
        type_ (SearchAvailableNumbersType):
        szu (str | Unset):  Example: Brisbane.
        block_size (SearchAvailableNumbersBlockSize | Unset):  Default: 1.
        bundle (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchAvailableNumbersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
szu=szu,
block_size=block_size,
bundle=bundle,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    type_: SearchAvailableNumbersType,
    szu: str | Unset = UNSET,
    block_size: SearchAvailableNumbersBlockSize | Unset = 1,
    bundle: UUID | Unset = UNSET,

) -> Error | SearchAvailableNumbersResponse200 | None:
    """ Search Available Numbers

     >**Required Scope(s):** voice:read

    Returns up to five numbers you can order now. For a block, it returns the
    block you would get. Each comes with its monthly and setup price per
    number, as the portal's Order Numbers page shows them. Our own stock comes
    first. If we hold none for an Australian geographic number, you get an
    `offer` instead. It reserves nothing until you order it with its
    `offerId`. An offer is never made inside a bundle.

    To reserve a single number of ours, hold it with `POST /numbers/holds`,
    then order it.

    Args:
        type_ (SearchAvailableNumbersType):
        szu (str | Unset):  Example: Brisbane.
        block_size (SearchAvailableNumbersBlockSize | Unset):  Default: 1.
        bundle (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchAvailableNumbersResponse200
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,
szu=szu,
block_size=block_size,
bundle=bundle,

    )).parsed
