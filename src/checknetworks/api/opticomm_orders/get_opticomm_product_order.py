from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_product_order import OpticommProductOrder
from typing import cast



def _get_kwargs(
    order_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/productOrders/{order_id}".format(order_id=quote(str(order_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OpticommProductOrder | None:
    if response.status_code == 200:
        response_200 = OpticommProductOrder.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OpticommProductOrder]:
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

) -> Response[Error | OpticommProductOrder]:
    """ Retrieve Product Order

     >**Required Scope(s):** data:read

    Returns one product order by its Opticomm Order ID, as the carrier's own
    `ProductOrder` document. We keep it current from the carrier's order
    lifecycle notifications. A Connect we hold for its provisioning request
    is read by its PND until the provisioning call places it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommProductOrder]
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

) -> Error | OpticommProductOrder | None:
    """ Retrieve Product Order

     >**Required Scope(s):** data:read

    Returns one product order by its Opticomm Order ID, as the carrier's own
    `ProductOrder` document. We keep it current from the carrier's order
    lifecycle notifications. A Connect we hold for its provisioning request
    is read by its PND until the provisioning call places it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommProductOrder
     """


    return sync_detailed(
        order_id=order_id,
client=client,

    ).parsed

async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | OpticommProductOrder]:
    """ Retrieve Product Order

     >**Required Scope(s):** data:read

    Returns one product order by its Opticomm Order ID, as the carrier's own
    `ProductOrder` document. We keep it current from the carrier's order
    lifecycle notifications. A Connect we hold for its provisioning request
    is read by its PND until the provisioning call places it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpticommProductOrder]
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

) -> Error | OpticommProductOrder | None:
    """ Retrieve Product Order

     >**Required Scope(s):** data:read

    Returns one product order by its Opticomm Order ID, as the carrier's own
    `ProductOrder` document. We keep it current from the carrier's order
    lifecycle notifications. A Connect we hold for its provisioning request
    is read by its PND until the provisioning call places it.

    Args:
        order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpticommProductOrder
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,

    )).parsed
