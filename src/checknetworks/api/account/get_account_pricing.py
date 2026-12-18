from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_pricing_response_200 import GetAccountPricingResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/pricing",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountPricingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountPricingResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountPricingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountPricingResponse200]:
    """ Get Pricing

     >**Required Scope(s):** billing:read

    Returns your current wholesale pricing: every product you can sell, with
    what you pay for it.

    Each row says what the product is (`family`), how it is charged
    (`billingInterval`, `chargedPer`, `termMonths`) and how to order it
    (`order`), so you can list, group and order your products from it
    alone. A price-on-application product we have not priced for you yet is
    a row with `priceOnApplication` true and no money fields. The PAYG SIP
    trunk is a row with no money fields too: its calls are priced by
    destination, and `GET /account/pricing/call-rates` lists those rates.

    This is the price you pay. Do not disclose it to your customers or publicly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountPricingResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountPricingResponse200 | None:
    """ Get Pricing

     >**Required Scope(s):** billing:read

    Returns your current wholesale pricing: every product you can sell, with
    what you pay for it.

    Each row says what the product is (`family`), how it is charged
    (`billingInterval`, `chargedPer`, `termMonths`) and how to order it
    (`order`), so you can list, group and order your products from it
    alone. A price-on-application product we have not priced for you yet is
    a row with `priceOnApplication` true and no money fields. The PAYG SIP
    trunk is a row with no money fields too: its calls are priced by
    destination, and `GET /account/pricing/call-rates` lists those rates.

    This is the price you pay. Do not disclose it to your customers or publicly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountPricingResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountPricingResponse200]:
    """ Get Pricing

     >**Required Scope(s):** billing:read

    Returns your current wholesale pricing: every product you can sell, with
    what you pay for it.

    Each row says what the product is (`family`), how it is charged
    (`billingInterval`, `chargedPer`, `termMonths`) and how to order it
    (`order`), so you can list, group and order your products from it
    alone. A price-on-application product we have not priced for you yet is
    a row with `priceOnApplication` true and no money fields. The PAYG SIP
    trunk is a row with no money fields too: its calls are priced by
    destination, and `GET /account/pricing/call-rates` lists those rates.

    This is the price you pay. Do not disclose it to your customers or publicly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountPricingResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountPricingResponse200 | None:
    """ Get Pricing

     >**Required Scope(s):** billing:read

    Returns your current wholesale pricing: every product you can sell, with
    what you pay for it.

    Each row says what the product is (`family`), how it is charged
    (`billingInterval`, `chargedPer`, `termMonths`) and how to order it
    (`order`), so you can list, group and order your products from it
    alone. A price-on-application product we have not priced for you yet is
    a row with `priceOnApplication` true and no money fields. The PAYG SIP
    trunk is a row with no money fields too: its calls are priced by
    destination, and `GET /account/pricing/call-rates` lists those rates.

    This is the price you pay. Do not disclose it to your customers or publicly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountPricingResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
