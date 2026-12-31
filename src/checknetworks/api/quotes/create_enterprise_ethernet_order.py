from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_enterprise_ethernet_order_body import CreateEnterpriseEthernetOrderBody
from ...models.create_enterprise_ethernet_order_response_201 import CreateEnterpriseEthernetOrderResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateEnterpriseEthernetOrderBody,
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
        "url": "/nbn/enterprise-ethernet/orders",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEnterpriseEthernetOrderResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEnterpriseEthernetOrderResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEnterpriseEthernetOrderResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEnterpriseEthernetOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEnterpriseEthernetOrderResponse201 | Error]:
    """ Order Enterprise Ethernet on a quote

     >**Required Scope(s):** data:create

    Orders NBN Enterprise Ethernet at a premises, on one of your quotes for it
    that is still in date, as the portal's Order button on a quote does. The
    order is priced on the catalogue product its class of service, bandwidth
    and term pick at the quote's region and zone. See the price first with
    `GET /nbn/enterprise-ethernet/price`. No fibre build charge is raised by
    the order: our team adds any by hand.

    Our staff accept the order and place it with the carrier. Each step after,
    ours and the carrier's, sends `order.statusChanged` with `orderType:
    enterpriseEthernet`, and emails your users who have data order updates on.
    When the carrier completes it, the service is made for `endUser` and billing
    starts. Read the order any time with
    `GET /nbn/enterprise-ethernet/orders/{orderId}`.

    The choices are the carrier's own words, given as the enums below.

    A `422` names the field when the quote is not yours, is not in date or is
    for another premises, when `endUser` is not one of your business end users,
    or when the choices are not priced for your account. Give `externalRef` and
    `metadata` to keep your own reference: the service takes them once live. A
    reference another of your services or open orders holds is a `422`.

    An account that may not place orders is refused with `403 - forbidden` and
    the reason, as a data order is.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateEnterpriseEthernetOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEnterpriseEthernetOrderResponse201 | Error]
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
    body: CreateEnterpriseEthernetOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateEnterpriseEthernetOrderResponse201 | Error | None:
    """ Order Enterprise Ethernet on a quote

     >**Required Scope(s):** data:create

    Orders NBN Enterprise Ethernet at a premises, on one of your quotes for it
    that is still in date, as the portal's Order button on a quote does. The
    order is priced on the catalogue product its class of service, bandwidth
    and term pick at the quote's region and zone. See the price first with
    `GET /nbn/enterprise-ethernet/price`. No fibre build charge is raised by
    the order: our team adds any by hand.

    Our staff accept the order and place it with the carrier. Each step after,
    ours and the carrier's, sends `order.statusChanged` with `orderType:
    enterpriseEthernet`, and emails your users who have data order updates on.
    When the carrier completes it, the service is made for `endUser` and billing
    starts. Read the order any time with
    `GET /nbn/enterprise-ethernet/orders/{orderId}`.

    The choices are the carrier's own words, given as the enums below.

    A `422` names the field when the quote is not yours, is not in date or is
    for another premises, when `endUser` is not one of your business end users,
    or when the choices are not priced for your account. Give `externalRef` and
    `metadata` to keep your own reference: the service takes them once live. A
    reference another of your services or open orders holds is a `422`.

    An account that may not place orders is refused with `403 - forbidden` and
    the reason, as a data order is.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateEnterpriseEthernetOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEnterpriseEthernetOrderResponse201 | Error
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
    body: CreateEnterpriseEthernetOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEnterpriseEthernetOrderResponse201 | Error]:
    """ Order Enterprise Ethernet on a quote

     >**Required Scope(s):** data:create

    Orders NBN Enterprise Ethernet at a premises, on one of your quotes for it
    that is still in date, as the portal's Order button on a quote does. The
    order is priced on the catalogue product its class of service, bandwidth
    and term pick at the quote's region and zone. See the price first with
    `GET /nbn/enterprise-ethernet/price`. No fibre build charge is raised by
    the order: our team adds any by hand.

    Our staff accept the order and place it with the carrier. Each step after,
    ours and the carrier's, sends `order.statusChanged` with `orderType:
    enterpriseEthernet`, and emails your users who have data order updates on.
    When the carrier completes it, the service is made for `endUser` and billing
    starts. Read the order any time with
    `GET /nbn/enterprise-ethernet/orders/{orderId}`.

    The choices are the carrier's own words, given as the enums below.

    A `422` names the field when the quote is not yours, is not in date or is
    for another premises, when `endUser` is not one of your business end users,
    or when the choices are not priced for your account. Give `externalRef` and
    `metadata` to keep your own reference: the service takes them once live. A
    reference another of your services or open orders holds is a `422`.

    An account that may not place orders is refused with `403 - forbidden` and
    the reason, as a data order is.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateEnterpriseEthernetOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEnterpriseEthernetOrderResponse201 | Error]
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
    body: CreateEnterpriseEthernetOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateEnterpriseEthernetOrderResponse201 | Error | None:
    """ Order Enterprise Ethernet on a quote

     >**Required Scope(s):** data:create

    Orders NBN Enterprise Ethernet at a premises, on one of your quotes for it
    that is still in date, as the portal's Order button on a quote does. The
    order is priced on the catalogue product its class of service, bandwidth
    and term pick at the quote's region and zone. See the price first with
    `GET /nbn/enterprise-ethernet/price`. No fibre build charge is raised by
    the order: our team adds any by hand.

    Our staff accept the order and place it with the carrier. Each step after,
    ours and the carrier's, sends `order.statusChanged` with `orderType:
    enterpriseEthernet`, and emails your users who have data order updates on.
    When the carrier completes it, the service is made for `endUser` and billing
    starts. Read the order any time with
    `GET /nbn/enterprise-ethernet/orders/{orderId}`.

    The choices are the carrier's own words, given as the enums below.

    A `422` names the field when the quote is not yours, is not in date or is
    for another premises, when `endUser` is not one of your business end users,
    or when the choices are not priced for your account. Give `externalRef` and
    `metadata` to keep your own reference: the service takes them once live. A
    reference another of your services or open orders holds is a `422`.

    An account that may not place orders is refused with `403 - forbidden` and
    the reason, as a data order is.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateEnterpriseEthernetOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEnterpriseEthernetOrderResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
