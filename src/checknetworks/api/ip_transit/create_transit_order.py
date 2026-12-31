from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_transit_order_body import CreateTransitOrderBody
from ...models.create_transit_order_response_201 import CreateTransitOrderResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateTransitOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/orders",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateTransitOrderResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateTransitOrderResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateTransitOrderResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTransitOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTransitOrderResponse201 | Error]:
    """ Order IP Transit

     >**Required Scope(s):** transit:create

    Orders an IP transit service, as the portal's Order IP Transit page
    does. We record the order and start building it at once: we check it,
    assign the addressing and set up our side. Follow it with `GET
    /transit/orders/{orderId}` or the `transit.orderStatusChanged` event.
    The service it becomes goes live on `service.provisioned`.

    Choose a delivery option from `GET /transit/offerings`, a port speed
    and a commit in Mbps. The port is 10G unless you name a faster one in
    `portSpeedMbps`; the offering's `ports` gives each port's monthly price.
    An order for a faster port with no price for your account is recorded
    `awaiting_approval` and nothing is built until we approve it (it is then
    `placed`) or decline it (`cancelled`, with `declinedReason`). The commit
    is at most the offering's capacity and the port's speed. `burstPolicy: burst_95th` lets the service
    burst above
    its commit, on an offering that may burst.

    `mode: static` routes an assignment of our IPv4 addresses to you, of
    the size in `requestedPrefixV4`. `mode: bgp` peers with your network:
      - Give `peerAsn`, your public AS number, proved first with `GET
        /transit/asn-contacts`, `POST /transit/asn-proofs` and its check.
        Send the proof's id as `asnProofId`. We check the proof again when
        we validate the order, and an order on a proof that did not pass
        goes to our staff (`exception`).
      - Give either `asSet`, the AS-SET we filter your routes on, or
        `prefixes`, up to 50 prefixes you will announce. Not both. IPv4
        prefixes are no longer than /24 and IPv6 no longer than /48. A
        prefix that is ours or another customer's is refused.

    IPv6 is included at no charge: a static service also has a `/48` routed
    to you, and a BGP service a `/127` link to us for its IPv6 session
    beside the IPv4 `/31`. The order's `includedPrefixV6` names it, and the
    service's `prefixes` and `linknet` hold the addresses once it is set up.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we set it up.
    A reference another of your transit services holds, or another open
    transit order holds for its service, is a `422` before anything is
    recorded.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason. That covers its credit or an onboarding check.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTransitOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTransitOrderResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateTransitOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTransitOrderResponse201 | Error | None:
    """ Order IP Transit

     >**Required Scope(s):** transit:create

    Orders an IP transit service, as the portal's Order IP Transit page
    does. We record the order and start building it at once: we check it,
    assign the addressing and set up our side. Follow it with `GET
    /transit/orders/{orderId}` or the `transit.orderStatusChanged` event.
    The service it becomes goes live on `service.provisioned`.

    Choose a delivery option from `GET /transit/offerings`, a port speed
    and a commit in Mbps. The port is 10G unless you name a faster one in
    `portSpeedMbps`; the offering's `ports` gives each port's monthly price.
    An order for a faster port with no price for your account is recorded
    `awaiting_approval` and nothing is built until we approve it (it is then
    `placed`) or decline it (`cancelled`, with `declinedReason`). The commit
    is at most the offering's capacity and the port's speed. `burstPolicy: burst_95th` lets the service
    burst above
    its commit, on an offering that may burst.

    `mode: static` routes an assignment of our IPv4 addresses to you, of
    the size in `requestedPrefixV4`. `mode: bgp` peers with your network:
      - Give `peerAsn`, your public AS number, proved first with `GET
        /transit/asn-contacts`, `POST /transit/asn-proofs` and its check.
        Send the proof's id as `asnProofId`. We check the proof again when
        we validate the order, and an order on a proof that did not pass
        goes to our staff (`exception`).
      - Give either `asSet`, the AS-SET we filter your routes on, or
        `prefixes`, up to 50 prefixes you will announce. Not both. IPv4
        prefixes are no longer than /24 and IPv6 no longer than /48. A
        prefix that is ours or another customer's is refused.

    IPv6 is included at no charge: a static service also has a `/48` routed
    to you, and a BGP service a `/127` link to us for its IPv6 session
    beside the IPv4 `/31`. The order's `includedPrefixV6` names it, and the
    service's `prefixes` and `linknet` hold the addresses once it is set up.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we set it up.
    A reference another of your transit services holds, or another open
    transit order holds for its service, is a `422` before anything is
    recorded.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason. That covers its credit or an onboarding check.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTransitOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTransitOrderResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTransitOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTransitOrderResponse201 | Error]:
    """ Order IP Transit

     >**Required Scope(s):** transit:create

    Orders an IP transit service, as the portal's Order IP Transit page
    does. We record the order and start building it at once: we check it,
    assign the addressing and set up our side. Follow it with `GET
    /transit/orders/{orderId}` or the `transit.orderStatusChanged` event.
    The service it becomes goes live on `service.provisioned`.

    Choose a delivery option from `GET /transit/offerings`, a port speed
    and a commit in Mbps. The port is 10G unless you name a faster one in
    `portSpeedMbps`; the offering's `ports` gives each port's monthly price.
    An order for a faster port with no price for your account is recorded
    `awaiting_approval` and nothing is built until we approve it (it is then
    `placed`) or decline it (`cancelled`, with `declinedReason`). The commit
    is at most the offering's capacity and the port's speed. `burstPolicy: burst_95th` lets the service
    burst above
    its commit, on an offering that may burst.

    `mode: static` routes an assignment of our IPv4 addresses to you, of
    the size in `requestedPrefixV4`. `mode: bgp` peers with your network:
      - Give `peerAsn`, your public AS number, proved first with `GET
        /transit/asn-contacts`, `POST /transit/asn-proofs` and its check.
        Send the proof's id as `asnProofId`. We check the proof again when
        we validate the order, and an order on a proof that did not pass
        goes to our staff (`exception`).
      - Give either `asSet`, the AS-SET we filter your routes on, or
        `prefixes`, up to 50 prefixes you will announce. Not both. IPv4
        prefixes are no longer than /24 and IPv6 no longer than /48. A
        prefix that is ours or another customer's is refused.

    IPv6 is included at no charge: a static service also has a `/48` routed
    to you, and a BGP service a `/127` link to us for its IPv6 session
    beside the IPv4 `/31`. The order's `includedPrefixV6` names it, and the
    service's `prefixes` and `linknet` hold the addresses once it is set up.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we set it up.
    A reference another of your transit services holds, or another open
    transit order holds for its service, is a `422` before anything is
    recorded.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason. That covers its credit or an onboarding check.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTransitOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTransitOrderResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateTransitOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTransitOrderResponse201 | Error | None:
    """ Order IP Transit

     >**Required Scope(s):** transit:create

    Orders an IP transit service, as the portal's Order IP Transit page
    does. We record the order and start building it at once: we check it,
    assign the addressing and set up our side. Follow it with `GET
    /transit/orders/{orderId}` or the `transit.orderStatusChanged` event.
    The service it becomes goes live on `service.provisioned`.

    Choose a delivery option from `GET /transit/offerings`, a port speed
    and a commit in Mbps. The port is 10G unless you name a faster one in
    `portSpeedMbps`; the offering's `ports` gives each port's monthly price.
    An order for a faster port with no price for your account is recorded
    `awaiting_approval` and nothing is built until we approve it (it is then
    `placed`) or decline it (`cancelled`, with `declinedReason`). The commit
    is at most the offering's capacity and the port's speed. `burstPolicy: burst_95th` lets the service
    burst above
    its commit, on an offering that may burst.

    `mode: static` routes an assignment of our IPv4 addresses to you, of
    the size in `requestedPrefixV4`. `mode: bgp` peers with your network:
      - Give `peerAsn`, your public AS number, proved first with `GET
        /transit/asn-contacts`, `POST /transit/asn-proofs` and its check.
        Send the proof's id as `asnProofId`. We check the proof again when
        we validate the order, and an order on a proof that did not pass
        goes to our staff (`exception`).
      - Give either `asSet`, the AS-SET we filter your routes on, or
        `prefixes`, up to 50 prefixes you will announce. Not both. IPv4
        prefixes are no longer than /24 and IPv6 no longer than /48. A
        prefix that is ours or another customer's is refused.

    IPv6 is included at no charge: a static service also has a `/48` routed
    to you, and a BGP service a `/127` link to us for its IPv6 session
    beside the IPv4 `/31`. The order's `includedPrefixV6` names it, and the
    service's `prefixes` and `linknet` hold the addresses once it is set up.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we set it up.
    A reference another of your transit services holds, or another open
    transit order holds for its service, is a `422` before anything is
    recorded.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason. That covers its credit or an onboarding check.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTransitOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTransitOrderResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
