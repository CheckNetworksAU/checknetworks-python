from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_opticomm_provision_order_body import PostOpticommProvisionOrderBody
from ...models.post_opticomm_provision_order_response_200 import PostOpticommProvisionOrderResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostOpticommProvisionOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/opticomm/provisioning/order",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostOpticommProvisionOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = PostOpticommProvisionOrderResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostOpticommProvisionOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommProvisionOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostOpticommProvisionOrderResponse200]:
    """ Provision an Opticomm Service

     >**Required Scope(s):** data:create

    Provisions a Connect Order as a service on the Check Networks network —
    its authentication identity, addressing, VLAN tags and edge configuration.

    This is a separate step from ordering the tail. The Product Order API
    (`POST /opticomm/productOrders`, orderType Connect) orders the access
    service from Opticomm; this builds the service on our side and links it
    to that order.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if this is never called for an order,
    the service never goes live. You may call it at any point after the order
    is placed: ask before the carrier has finished and the service is built as
    soon as it delivers; ask afterwards and it is built immediately.

    The same endpoint serves both delivery modes — supply `destination` for a
    Layer 2 handoff, or the Layer 3 fields (`fixedIp`, `ipv6Method`,
    `protocol`) for a Layer 3 service. Do not mix the two.

    Your settings can be changed by calling this again, up until the service
    is built. After that, changes require a Modify Order.

    If the order is later rejected or cancelled by the carrier, the
    provisioning request is cancelled with it.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommProvisionOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostOpticommProvisionOrderResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: PostOpticommProvisionOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostOpticommProvisionOrderResponse200 | None:
    """ Provision an Opticomm Service

     >**Required Scope(s):** data:create

    Provisions a Connect Order as a service on the Check Networks network —
    its authentication identity, addressing, VLAN tags and edge configuration.

    This is a separate step from ordering the tail. The Product Order API
    (`POST /opticomm/productOrders`, orderType Connect) orders the access
    service from Opticomm; this builds the service on our side and links it
    to that order.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if this is never called for an order,
    the service never goes live. You may call it at any point after the order
    is placed: ask before the carrier has finished and the service is built as
    soon as it delivers; ask afterwards and it is built immediately.

    The same endpoint serves both delivery modes — supply `destination` for a
    Layer 2 handoff, or the Layer 3 fields (`fixedIp`, `ipv6Method`,
    `protocol`) for a Layer 3 service. Do not mix the two.

    Your settings can be changed by calling this again, up until the service
    is built. After that, changes require a Modify Order.

    If the order is later rejected or cancelled by the carrier, the
    provisioning request is cancelled with it.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommProvisionOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostOpticommProvisionOrderResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostOpticommProvisionOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostOpticommProvisionOrderResponse200]:
    """ Provision an Opticomm Service

     >**Required Scope(s):** data:create

    Provisions a Connect Order as a service on the Check Networks network —
    its authentication identity, addressing, VLAN tags and edge configuration.

    This is a separate step from ordering the tail. The Product Order API
    (`POST /opticomm/productOrders`, orderType Connect) orders the access
    service from Opticomm; this builds the service on our side and links it
    to that order.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if this is never called for an order,
    the service never goes live. You may call it at any point after the order
    is placed: ask before the carrier has finished and the service is built as
    soon as it delivers; ask afterwards and it is built immediately.

    The same endpoint serves both delivery modes — supply `destination` for a
    Layer 2 handoff, or the Layer 3 fields (`fixedIp`, `ipv6Method`,
    `protocol`) for a Layer 3 service. Do not mix the two.

    Your settings can be changed by calling this again, up until the service
    is built. After that, changes require a Modify Order.

    If the order is later rejected or cancelled by the carrier, the
    provisioning request is cancelled with it.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommProvisionOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostOpticommProvisionOrderResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostOpticommProvisionOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostOpticommProvisionOrderResponse200 | None:
    """ Provision an Opticomm Service

     >**Required Scope(s):** data:create

    Provisions a Connect Order as a service on the Check Networks network —
    its authentication identity, addressing, VLAN tags and edge configuration.

    This is a separate step from ordering the tail. The Product Order API
    (`POST /opticomm/productOrders`, orderType Connect) orders the access
    service from Opticomm; this builds the service on our side and links it
    to that order.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if this is never called for an order,
    the service never goes live. You may call it at any point after the order
    is placed: ask before the carrier has finished and the service is built as
    soon as it delivers; ask afterwards and it is built immediately.

    The same endpoint serves both delivery modes — supply `destination` for a
    Layer 2 handoff, or the Layer 3 fields (`fixedIp`, `ipv6Method`,
    `protocol`) for a Layer 3 service. Do not mix the two.

    Your settings can be changed by calling this again, up until the service
    is built. After that, changes require a Modify Order.

    If the order is later rejected or cancelled by the carrier, the
    provisioning request is cancelled with it.

    Args:
        idempotency_key (str | Unset):
        body (PostOpticommProvisionOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostOpticommProvisionOrderResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
