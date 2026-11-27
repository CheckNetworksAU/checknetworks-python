from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_order_expand_item import check_get_data_order_expand_item
from ...models.get_data_order_expand_item import GetDataOrderExpandItem
from ...models.get_data_order_response_200 import GetDataOrderResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    order_id: str,
    *,
    expand: list[GetDataOrderExpandItem] | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_expand: list[str] | Unset = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item: str = expand_item_data
            json_expand.append(expand_item)


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/orders/{order_id}".format(order_id=quote(str(order_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetDataOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetDataOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataOrderExpandItem] | Unset = UNSET,

) -> Response[Error | GetDataOrderResponse200]:
    """ Retrieve an Order

     One order, whichever network delivers it, in the same shape for all of
    them. Use the ID from the order list.

    Args:
        order_id (str):
        expand (list[GetDataOrderExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataOrderExpandItem] | Unset = UNSET,

) -> Error | GetDataOrderResponse200 | None:
    """ Retrieve an Order

     One order, whichever network delivers it, in the same shape for all of
    them. Use the ID from the order list.

    Args:
        order_id (str):
        expand (list[GetDataOrderExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrderResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,
expand=expand,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataOrderExpandItem] | Unset = UNSET,

) -> Response[Error | GetDataOrderResponse200]:
    """ Retrieve an Order

     One order, whichever network delivers it, in the same shape for all of
    them. Use the ID from the order list.

    Args:
        order_id (str):
        expand (list[GetDataOrderExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataOrderExpandItem] | Unset = UNSET,

) -> Error | GetDataOrderResponse200 | None:
    """ Retrieve an Order

     One order, whichever network delivers it, in the same shape for all of
    them. Use the ID from the order list.

    Args:
        order_id (str):
        expand (list[GetDataOrderExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataOrderResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,
expand=expand,

    )).parsed
