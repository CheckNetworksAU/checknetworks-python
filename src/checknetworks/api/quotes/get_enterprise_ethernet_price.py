from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_enterprise_ethernet_price_bandwidth import check_get_enterprise_ethernet_price_bandwidth
from ...models.get_enterprise_ethernet_price_bandwidth import GetEnterpriseEthernetPriceBandwidth
from ...models.get_enterprise_ethernet_price_class_of_service import check_get_enterprise_ethernet_price_class_of_service
from ...models.get_enterprise_ethernet_price_class_of_service import GetEnterpriseEthernetPriceClassOfService
from ...models.get_enterprise_ethernet_price_response_200 import GetEnterpriseEthernetPriceResponse200
from ...models.get_enterprise_ethernet_price_term import check_get_enterprise_ethernet_price_term
from ...models.get_enterprise_ethernet_price_term import GetEnterpriseEthernetPriceTerm
from typing import cast



def _get_kwargs(
    *,
    quote_id: str,
    class_of_service: GetEnterpriseEthernetPriceClassOfService,
    bandwidth: GetEnterpriseEthernetPriceBandwidth,
    term: GetEnterpriseEthernetPriceTerm,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["quoteId"] = quote_id

    json_class_of_service: str = class_of_service
    params["classOfService"] = json_class_of_service

    json_bandwidth: int = bandwidth
    params["bandwidth"] = json_bandwidth

    json_term: int = term
    params["term"] = json_term


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/enterprise-ethernet/price",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEnterpriseEthernetPriceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEnterpriseEthernetPriceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEnterpriseEthernetPriceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    quote_id: str,
    class_of_service: GetEnterpriseEthernetPriceClassOfService,
    bandwidth: GetEnterpriseEthernetPriceBandwidth,
    term: GetEnterpriseEthernetPriceTerm,

) -> Response[Error | GetEnterpriseEthernetPriceResponse200]:
    """ Price Enterprise Ethernet on a quote

     >**Required Scope(s):** data:read

    The monthly price and setup fee your account pays for Enterprise Ethernet
    on one of your in-date quotes, for a class of service, bandwidth and term.
    It is the catalogue product those choices pick at the quote's region and
    zone, at your price, and the one `POST /nbn/enterprise-ethernet/orders`
    would order. The quote's fibre build cost is not in it.

    A quote that is not yours or not in date is a `422` naming `quoteId`. A
    choice not priced for your account is a `422` naming `bandwidth`.

    Args:
        quote_id (str):  Example: EEQ-0003442570.
        class_of_service (GetEnterpriseEthernetPriceClassOfService):
        bandwidth (GetEnterpriseEthernetPriceBandwidth):
        term (GetEnterpriseEthernetPriceTerm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEnterpriseEthernetPriceResponse200]
     """


    kwargs = _get_kwargs(
        quote_id=quote_id,
class_of_service=class_of_service,
bandwidth=bandwidth,
term=term,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    quote_id: str,
    class_of_service: GetEnterpriseEthernetPriceClassOfService,
    bandwidth: GetEnterpriseEthernetPriceBandwidth,
    term: GetEnterpriseEthernetPriceTerm,

) -> Error | GetEnterpriseEthernetPriceResponse200 | None:
    """ Price Enterprise Ethernet on a quote

     >**Required Scope(s):** data:read

    The monthly price and setup fee your account pays for Enterprise Ethernet
    on one of your in-date quotes, for a class of service, bandwidth and term.
    It is the catalogue product those choices pick at the quote's region and
    zone, at your price, and the one `POST /nbn/enterprise-ethernet/orders`
    would order. The quote's fibre build cost is not in it.

    A quote that is not yours or not in date is a `422` naming `quoteId`. A
    choice not priced for your account is a `422` naming `bandwidth`.

    Args:
        quote_id (str):  Example: EEQ-0003442570.
        class_of_service (GetEnterpriseEthernetPriceClassOfService):
        bandwidth (GetEnterpriseEthernetPriceBandwidth):
        term (GetEnterpriseEthernetPriceTerm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEnterpriseEthernetPriceResponse200
     """


    return sync_detailed(
        client=client,
quote_id=quote_id,
class_of_service=class_of_service,
bandwidth=bandwidth,
term=term,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    quote_id: str,
    class_of_service: GetEnterpriseEthernetPriceClassOfService,
    bandwidth: GetEnterpriseEthernetPriceBandwidth,
    term: GetEnterpriseEthernetPriceTerm,

) -> Response[Error | GetEnterpriseEthernetPriceResponse200]:
    """ Price Enterprise Ethernet on a quote

     >**Required Scope(s):** data:read

    The monthly price and setup fee your account pays for Enterprise Ethernet
    on one of your in-date quotes, for a class of service, bandwidth and term.
    It is the catalogue product those choices pick at the quote's region and
    zone, at your price, and the one `POST /nbn/enterprise-ethernet/orders`
    would order. The quote's fibre build cost is not in it.

    A quote that is not yours or not in date is a `422` naming `quoteId`. A
    choice not priced for your account is a `422` naming `bandwidth`.

    Args:
        quote_id (str):  Example: EEQ-0003442570.
        class_of_service (GetEnterpriseEthernetPriceClassOfService):
        bandwidth (GetEnterpriseEthernetPriceBandwidth):
        term (GetEnterpriseEthernetPriceTerm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEnterpriseEthernetPriceResponse200]
     """


    kwargs = _get_kwargs(
        quote_id=quote_id,
class_of_service=class_of_service,
bandwidth=bandwidth,
term=term,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    quote_id: str,
    class_of_service: GetEnterpriseEthernetPriceClassOfService,
    bandwidth: GetEnterpriseEthernetPriceBandwidth,
    term: GetEnterpriseEthernetPriceTerm,

) -> Error | GetEnterpriseEthernetPriceResponse200 | None:
    """ Price Enterprise Ethernet on a quote

     >**Required Scope(s):** data:read

    The monthly price and setup fee your account pays for Enterprise Ethernet
    on one of your in-date quotes, for a class of service, bandwidth and term.
    It is the catalogue product those choices pick at the quote's region and
    zone, at your price, and the one `POST /nbn/enterprise-ethernet/orders`
    would order. The quote's fibre build cost is not in it.

    A quote that is not yours or not in date is a `422` naming `quoteId`. A
    choice not priced for your account is a `422` naming `bandwidth`.

    Args:
        quote_id (str):  Example: EEQ-0003442570.
        class_of_service (GetEnterpriseEthernetPriceClassOfService):
        bandwidth (GetEnterpriseEthernetPriceBandwidth):
        term (GetEnterpriseEthernetPriceTerm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEnterpriseEthernetPriceResponse200
     """


    return (await asyncio_detailed(
        client=client,
quote_id=quote_id,
class_of_service=class_of_service,
bandwidth=bandwidth,
term=term,

    )).parsed
