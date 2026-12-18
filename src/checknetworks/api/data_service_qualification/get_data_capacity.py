from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_capacity_delivery_mode import check_get_data_capacity_delivery_mode
from ...models.get_data_capacity_delivery_mode import GetDataCapacityDeliveryMode
from ...models.get_data_capacity_response_200 import GetDataCapacityResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    loc_id: str,
    services: int,
    down_mbps: int,
    delivery_mode: GetDataCapacityDeliveryMode | Unset = 'l3',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["locId"] = loc_id

    params["services"] = services

    params["downMbps"] = down_mbps

    json_delivery_mode: str | Unset = UNSET
    if not isinstance(delivery_mode, Unset):
        json_delivery_mode = delivery_mode

    params["deliveryMode"] = json_delivery_mode


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/capacity",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataCapacityResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataCapacityResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataCapacityResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    services: int,
    down_mbps: int,
    delivery_mode: GetDataCapacityDeliveryMode | Unset = 'l3',

) -> Response[Error | GetDataCapacityResponse200]:
    """ Check whether a premises' path has room for more services

     Asks whether the path that would serve your orders has room. Use it before you place many orders in
    one area. The path is the one an order at this premises would use. That is our NNI to the carrier at
    the premises' POI. For a Layer 2 handoff it also includes your own interconnect. The answer is
    `hasCapacity` only. We return no headroom, utilisation or contracted figure.

    The check is advice. If it answers false, we still accept and build an order you place. A path over
    capacity is slower at busy times. We don't refuse the order.

    Args:
        loc_id (str):
        services (int):
        down_mbps (int):
        delivery_mode (GetDataCapacityDeliveryMode | Unset):  Default: 'l3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataCapacityResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
services=services,
down_mbps=down_mbps,
delivery_mode=delivery_mode,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    services: int,
    down_mbps: int,
    delivery_mode: GetDataCapacityDeliveryMode | Unset = 'l3',

) -> Error | GetDataCapacityResponse200 | None:
    """ Check whether a premises' path has room for more services

     Asks whether the path that would serve your orders has room. Use it before you place many orders in
    one area. The path is the one an order at this premises would use. That is our NNI to the carrier at
    the premises' POI. For a Layer 2 handoff it also includes your own interconnect. The answer is
    `hasCapacity` only. We return no headroom, utilisation or contracted figure.

    The check is advice. If it answers false, we still accept and build an order you place. A path over
    capacity is slower at busy times. We don't refuse the order.

    Args:
        loc_id (str):
        services (int):
        down_mbps (int):
        delivery_mode (GetDataCapacityDeliveryMode | Unset):  Default: 'l3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataCapacityResponse200
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
services=services,
down_mbps=down_mbps,
delivery_mode=delivery_mode,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    services: int,
    down_mbps: int,
    delivery_mode: GetDataCapacityDeliveryMode | Unset = 'l3',

) -> Response[Error | GetDataCapacityResponse200]:
    """ Check whether a premises' path has room for more services

     Asks whether the path that would serve your orders has room. Use it before you place many orders in
    one area. The path is the one an order at this premises would use. That is our NNI to the carrier at
    the premises' POI. For a Layer 2 handoff it also includes your own interconnect. The answer is
    `hasCapacity` only. We return no headroom, utilisation or contracted figure.

    The check is advice. If it answers false, we still accept and build an order you place. A path over
    capacity is slower at busy times. We don't refuse the order.

    Args:
        loc_id (str):
        services (int):
        down_mbps (int):
        delivery_mode (GetDataCapacityDeliveryMode | Unset):  Default: 'l3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataCapacityResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
services=services,
down_mbps=down_mbps,
delivery_mode=delivery_mode,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    services: int,
    down_mbps: int,
    delivery_mode: GetDataCapacityDeliveryMode | Unset = 'l3',

) -> Error | GetDataCapacityResponse200 | None:
    """ Check whether a premises' path has room for more services

     Asks whether the path that would serve your orders has room. Use it before you place many orders in
    one area. The path is the one an order at this premises would use. That is our NNI to the carrier at
    the premises' POI. For a Layer 2 handoff it also includes your own interconnect. The answer is
    `hasCapacity` only. We return no headroom, utilisation or contracted figure.

    The check is advice. If it answers false, we still accept and build an order you place. A path over
    capacity is slower at busy times. We don't refuse the order.

    Args:
        loc_id (str):
        services (int):
        down_mbps (int):
        delivery_mode (GetDataCapacityDeliveryMode | Unset):  Default: 'l3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataCapacityResponse200
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
services=services,
down_mbps=down_mbps,
delivery_mode=delivery_mode,

    )).parsed
