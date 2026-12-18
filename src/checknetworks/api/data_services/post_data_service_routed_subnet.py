from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_service_routed_subnet_result import DataServiceRoutedSubnetResult
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/{ref}/routed-subnet".format(ref=quote(str(ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataServiceRoutedSubnetResult | Error | None:
    if response.status_code == 200:
        response_200 = DataServiceRoutedSubnetResult.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = DataServiceRoutedSubnetResult.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DataServiceRoutedSubnetResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceRoutedSubnetResult | Error]:
    """ Add a Routed /29 to a Service

     Adds a routed IPv4 /29 to a live service, as the portal's Add does. We
    route it to the service's static IPv4 address, so the service needs a
    static address on our network first. It reaches the router when the
    session next connects. A monthly charge applies from today, pro-rated
    on the next invoice. You can set reverse DNS across the /29.

    `201` names the /29. A service that already has one answers `200` with
    it, and nothing changes. The service's `routedSubnet` names it from now
    on.

    `422` with `routed_subnet_not_offered` means the service cannot take
    one: it is not live, it is handed off at layer 2, the carrier holds its
    address, or its address is dynamic. `reason` says which. `409` with
    `ip_pool_missing` or `ip_pool_exhausted` means we have no /29 for it
    yet. Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceRoutedSubnetResult | Error]
     """


    kwargs = _get_kwargs(
        ref=ref,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceRoutedSubnetResult | Error | None:
    """ Add a Routed /29 to a Service

     Adds a routed IPv4 /29 to a live service, as the portal's Add does. We
    route it to the service's static IPv4 address, so the service needs a
    static address on our network first. It reaches the router when the
    session next connects. A monthly charge applies from today, pro-rated
    on the next invoice. You can set reverse DNS across the /29.

    `201` names the /29. A service that already has one answers `200` with
    it, and nothing changes. The service's `routedSubnet` names it from now
    on.

    `422` with `routed_subnet_not_offered` means the service cannot take
    one: it is not live, it is handed off at layer 2, the carrier holds its
    address, or its address is dynamic. `reason` says which. `409` with
    `ip_pool_missing` or `ip_pool_exhausted` means we have no /29 for it
    yet. Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceRoutedSubnetResult | Error
     """


    return sync_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataServiceRoutedSubnetResult | Error]:
    """ Add a Routed /29 to a Service

     Adds a routed IPv4 /29 to a live service, as the portal's Add does. We
    route it to the service's static IPv4 address, so the service needs a
    static address on our network first. It reaches the router when the
    session next connects. A monthly charge applies from today, pro-rated
    on the next invoice. You can set reverse DNS across the /29.

    `201` names the /29. A service that already has one answers `200` with
    it, and nothing changes. The service's `routedSubnet` names it from now
    on.

    `422` with `routed_subnet_not_offered` means the service cannot take
    one: it is not live, it is handed off at layer 2, the carrier holds its
    address, or its address is dynamic. `reason` says which. `409` with
    `ip_pool_missing` or `ip_pool_exhausted` means we have no /29 for it
    yet. Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataServiceRoutedSubnetResult | Error]
     """


    kwargs = _get_kwargs(
        ref=ref,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DataServiceRoutedSubnetResult | Error | None:
    """ Add a Routed /29 to a Service

     Adds a routed IPv4 /29 to a live service, as the portal's Add does. We
    route it to the service's static IPv4 address, so the service needs a
    static address on our network first. It reaches the router when the
    session next connects. A monthly charge applies from today, pro-rated
    on the next invoice. You can set reverse DNS across the /29.

    `201` names the /29. A service that already has one answers `200` with
    it, and nothing changes. The service's `routedSubnet` names it from now
    on.

    `422` with `routed_subnet_not_offered` means the service cannot take
    one: it is not live, it is handed off at layer 2, the carrier holds its
    address, or its address is dynamic. `reason` says which. `409` with
    `ip_pool_missing` or `ip_pool_exhausted` means we have no /29 for it
    yet. Contact support.

    Args:
        ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataServiceRoutedSubnetResult | Error
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
