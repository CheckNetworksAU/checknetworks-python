from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_order_response_200 import GetOrderResponse200
from typing import cast



def _get_kwargs(
    order_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/orders/product/{order_id}".format(order_id=quote(str(order_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetOrderResponse200]:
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

) -> Response[Error | GetOrderResponse200]:
    """ Retrieve an order using its Order ID

     Retrieve the current detail of one of your orders by its Order ID.

    Once an order has completed, its final detail is returned. While an order
    is still in progress, the latest available detail is returned so you can
    poll its status through to completion.

    An order that nbn does not hold yet is found by its PND and answered from
    Check Networks' own record, with no nbn detail: `state` Acknowledged while
    it is on its way to nbn, PendingReview if nbn could not accept it as Check
    Networks sent it (Check Networks will correct and resubmit it), or
    Rejected or Cancelled if it ended before reaching nbn. A known order is
    never a 404. Once nbn holds the order its `id` is the Order ID; a PND that
    was PendingReview keeps returning nbn's detail, and any other PND then
    finds nothing, so poll by the Order ID.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetOrderResponse200 | None:
    """ Retrieve an order using its Order ID

     Retrieve the current detail of one of your orders by its Order ID.

    Once an order has completed, its final detail is returned. While an order
    is still in progress, the latest available detail is returned so you can
    poll its status through to completion.

    An order that nbn does not hold yet is found by its PND and answered from
    Check Networks' own record, with no nbn detail: `state` Acknowledged while
    it is on its way to nbn, PendingReview if nbn could not accept it as Check
    Networks sent it (Check Networks will correct and resubmit it), or
    Rejected or Cancelled if it ended before reaching nbn. A known order is
    never a 404. Once nbn holds the order its `id` is the Order ID; a PND that
    was PendingReview keeps returning nbn's detail, and any other PND then
    finds nothing, so poll by the Order ID.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOrderResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetOrderResponse200]:
    """ Retrieve an order using its Order ID

     Retrieve the current detail of one of your orders by its Order ID.

    Once an order has completed, its final detail is returned. While an order
    is still in progress, the latest available detail is returned so you can
    poll its status through to completion.

    An order that nbn does not hold yet is found by its PND and answered from
    Check Networks' own record, with no nbn detail: `state` Acknowledged while
    it is on its way to nbn, PendingReview if nbn could not accept it as Check
    Networks sent it (Check Networks will correct and resubmit it), or
    Rejected or Cancelled if it ended before reaching nbn. A known order is
    never a 404. Once nbn holds the order its `id` is the Order ID; a PND that
    was PendingReview keeps returning nbn's detail, and any other PND then
    finds nothing, so poll by the Order ID.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetOrderResponse200 | None:
    """ Retrieve an order using its Order ID

     Retrieve the current detail of one of your orders by its Order ID.

    Once an order has completed, its final detail is returned. While an order
    is still in progress, the latest available detail is returned so you can
    poll its status through to completion.

    An order that nbn does not hold yet is found by its PND and answered from
    Check Networks' own record, with no nbn detail: `state` Acknowledged while
    it is on its way to nbn, PendingReview if nbn could not accept it as Check
    Networks sent it (Check Networks will correct and resubmit it), or
    Rejected or Cancelled if it ended before reaching nbn. A known order is
    never a 404. Once nbn holds the order its `id` is the Order ID; a PND that
    was PendingReview keeps returning nbn's detail, and any other PND then
    finds nothing, so poll by the Order ID.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOrderResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,

    )).parsed
