from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_retail_payment_gateways_response_200 import ListRetailPaymentGatewaysResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    brand: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/retail/payment-gateways",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListRetailPaymentGatewaysResponse200 | None:
    if response.status_code == 200:
        response_200 = ListRetailPaymentGatewaysResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListRetailPaymentGatewaysResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | ListRetailPaymentGatewaysResponse200]:
    """ List Payment Gateways

     >**Required Scope(s):** retail:read

    Returns whether each payment gateway you take your end users' payments
    through is connected and working. The gateways are Stripe, Square and
    GoCardless. It also says which payment methods each is on for. You get one
    row per gateway, connected or not. Use it to spot a broken gateway before
    your end users fail to pay.

    We check keys when they are saved in the portal or a gateway is switched
    back on. This read does not call the gateway. No key, webhook secret or
    callback address is returned. Connecting, changing and removing a gateway
    stay in the portal.

    This is only for an account that bills its end users. Otherwise it
    answers 404.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRetailPaymentGatewaysResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | ListRetailPaymentGatewaysResponse200 | None:
    """ List Payment Gateways

     >**Required Scope(s):** retail:read

    Returns whether each payment gateway you take your end users' payments
    through is connected and working. The gateways are Stripe, Square and
    GoCardless. It also says which payment methods each is on for. You get one
    row per gateway, connected or not. Use it to spot a broken gateway before
    your end users fail to pay.

    We check keys when they are saved in the portal or a gateway is switched
    back on. This read does not call the gateway. No key, webhook secret or
    callback address is returned. Connecting, changing and removing a gateway
    stay in the portal.

    This is only for an account that bills its end users. Otherwise it
    answers 404.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRetailPaymentGatewaysResponse200
     """


    return sync_detailed(
        client=client,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | ListRetailPaymentGatewaysResponse200]:
    """ List Payment Gateways

     >**Required Scope(s):** retail:read

    Returns whether each payment gateway you take your end users' payments
    through is connected and working. The gateways are Stripe, Square and
    GoCardless. It also says which payment methods each is on for. You get one
    row per gateway, connected or not. Use it to spot a broken gateway before
    your end users fail to pay.

    We check keys when they are saved in the portal or a gateway is switched
    back on. This read does not call the gateway. No key, webhook secret or
    callback address is returned. Connecting, changing and removing a gateway
    stay in the portal.

    This is only for an account that bills its end users. Otherwise it
    answers 404.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRetailPaymentGatewaysResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | ListRetailPaymentGatewaysResponse200 | None:
    """ List Payment Gateways

     >**Required Scope(s):** retail:read

    Returns whether each payment gateway you take your end users' payments
    through is connected and working. The gateways are Stripe, Square and
    GoCardless. It also says which payment methods each is on for. You get one
    row per gateway, connected or not. Use it to spot a broken gateway before
    your end users fail to pay.

    We check keys when they are saved in the portal or a gateway is switched
    back on. This read does not call the gateway. No key, webhook secret or
    callback address is returned. Connecting, changing and removing a gateway
    stay in the portal.

    This is only for an account that bills its end users. Otherwise it
    answers 404.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRetailPaymentGatewaysResponse200
     """


    return (await asyncio_detailed(
        client=client,
brand=brand,

    )).parsed
