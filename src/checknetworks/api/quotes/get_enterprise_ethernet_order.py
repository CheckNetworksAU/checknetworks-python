from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_enterprise_ethernet_order_response_200 import GetEnterpriseEthernetOrderResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    order_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/enterprise-ethernet/orders/{order_id}".format(order_id=quote(str(order_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEnterpriseEthernetOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEnterpriseEthernetOrderResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEnterpriseEthernetOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEnterpriseEthernetOrderResponse200]:
    """ Get an Enterprise Ethernet order

     >**Required Scope(s):** data:read

    One of your Enterprise Ethernet orders: its state, and once we have
    placed it with the carrier, the carrier's steps, delivery dates,
    reschedule reasons and notes, and whether its cancel point of no return
    has passed. Another account's order answers 404, as a missing one does.

    Args:
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEnterpriseEthernetOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    order_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEnterpriseEthernetOrderResponse200 | None:
    """ Get an Enterprise Ethernet order

     >**Required Scope(s):** data:read

    One of your Enterprise Ethernet orders: its state, and once we have
    placed it with the carrier, the carrier's steps, delivery dates,
    reschedule reasons and notes, and whether its cancel point of no return
    has passed. Another account's order answers 404, as a missing one does.

    Args:
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEnterpriseEthernetOrderResponse200
     """


    return sync_detailed(
        order_id=order_id,
client=client,

    ).parsed

async def asyncio_detailed(
    order_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEnterpriseEthernetOrderResponse200]:
    """ Get an Enterprise Ethernet order

     >**Required Scope(s):** data:read

    One of your Enterprise Ethernet orders: its state, and once we have
    placed it with the carrier, the carrier's steps, delivery dates,
    reschedule reasons and notes, and whether its cancel point of no return
    has passed. Another account's order answers 404, as a missing one does.

    Args:
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEnterpriseEthernetOrderResponse200]
     """


    kwargs = _get_kwargs(
        order_id=order_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    order_id: UUID,
    *,
    client: AuthenticatedClient,

) -> Error | GetEnterpriseEthernetOrderResponse200 | None:
    """ Get an Enterprise Ethernet order

     >**Required Scope(s):** data:read

    One of your Enterprise Ethernet orders: its state, and once we have
    placed it with the carrier, the carrier's steps, delivery dates,
    reschedule reasons and notes, and whether its cancel point of no return
    has passed. Another account's order answers 404, as a missing one does.

    Args:
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEnterpriseEthernetOrderResponse200
     """


    return (await asyncio_detailed(
        order_id=order_id,
client=client,

    )).parsed
