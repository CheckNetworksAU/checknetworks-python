from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bandwidth_product_sk_us import BandwidthProductSKUs
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    service_type: str | Unset = UNSET,
    serviceType: str | Unset = UNSET,
    cpi_ref: str | Unset = UNSET,
    tech_uplift: bool | Unset = UNSET,
    term_length: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["location_ref"] = location_ref

    params["locId"] = loc_id

    params["service_type"] = service_type

    params["serviceType"] = serviceType

    params["cpi_ref"] = cpi_ref

    params["techUplift"] = tech_uplift

    params["termLength"] = term_length


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/product_qualification/bandwidths",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BandwidthProductSKUs | Error | None:
    if response.status_code == 200:
        response_200 = BandwidthProductSKUs.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BandwidthProductSKUs | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    service_type: str | Unset = UNSET,
    serviceType: str | Unset = UNSET,
    cpi_ref: str | Unset = UNSET,
    tech_uplift: bool | Unset = UNSET,
    term_length: str | Unset = UNSET,

) -> Response[BandwidthProductSKUs | Error]:
    """ Eligible Bandwidth Products

     Retrieve eligible Bandwidth Product SKUs for a Location and Service Type, in Kinetix's Qualify
    Bandwidths document and without a `result` wrapper.

    Do this AFTER calling the Service Qualification > Single Site and Enterprise Ethernet endpoints with
    the `loc_id` to ensure accurate results are returned.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):
        service_type (str | Unset):
        serviceType (str | Unset):
        cpi_ref (str | Unset):
        tech_uplift (bool | Unset):
        term_length (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BandwidthProductSKUs | Error]
     """


    kwargs = _get_kwargs(
        location_ref=location_ref,
loc_id=loc_id,
service_type=service_type,
serviceType=serviceType,
cpi_ref=cpi_ref,
tech_uplift=tech_uplift,
term_length=term_length,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    service_type: str | Unset = UNSET,
    serviceType: str | Unset = UNSET,
    cpi_ref: str | Unset = UNSET,
    tech_uplift: bool | Unset = UNSET,
    term_length: str | Unset = UNSET,

) -> BandwidthProductSKUs | Error | None:
    """ Eligible Bandwidth Products

     Retrieve eligible Bandwidth Product SKUs for a Location and Service Type, in Kinetix's Qualify
    Bandwidths document and without a `result` wrapper.

    Do this AFTER calling the Service Qualification > Single Site and Enterprise Ethernet endpoints with
    the `loc_id` to ensure accurate results are returned.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):
        service_type (str | Unset):
        serviceType (str | Unset):
        cpi_ref (str | Unset):
        tech_uplift (bool | Unset):
        term_length (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BandwidthProductSKUs | Error
     """


    return sync_detailed(
        client=client,
location_ref=location_ref,
loc_id=loc_id,
service_type=service_type,
serviceType=serviceType,
cpi_ref=cpi_ref,
tech_uplift=tech_uplift,
term_length=term_length,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    service_type: str | Unset = UNSET,
    serviceType: str | Unset = UNSET,
    cpi_ref: str | Unset = UNSET,
    tech_uplift: bool | Unset = UNSET,
    term_length: str | Unset = UNSET,

) -> Response[BandwidthProductSKUs | Error]:
    """ Eligible Bandwidth Products

     Retrieve eligible Bandwidth Product SKUs for a Location and Service Type, in Kinetix's Qualify
    Bandwidths document and without a `result` wrapper.

    Do this AFTER calling the Service Qualification > Single Site and Enterprise Ethernet endpoints with
    the `loc_id` to ensure accurate results are returned.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):
        service_type (str | Unset):
        serviceType (str | Unset):
        cpi_ref (str | Unset):
        tech_uplift (bool | Unset):
        term_length (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BandwidthProductSKUs | Error]
     """


    kwargs = _get_kwargs(
        location_ref=location_ref,
loc_id=loc_id,
service_type=service_type,
serviceType=serviceType,
cpi_ref=cpi_ref,
tech_uplift=tech_uplift,
term_length=term_length,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    location_ref: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    service_type: str | Unset = UNSET,
    serviceType: str | Unset = UNSET,
    cpi_ref: str | Unset = UNSET,
    tech_uplift: bool | Unset = UNSET,
    term_length: str | Unset = UNSET,

) -> BandwidthProductSKUs | Error | None:
    """ Eligible Bandwidth Products

     Retrieve eligible Bandwidth Product SKUs for a Location and Service Type, in Kinetix's Qualify
    Bandwidths document and without a `result` wrapper.

    Do this AFTER calling the Service Qualification > Single Site and Enterprise Ethernet endpoints with
    the `loc_id` to ensure accurate results are returned.

    Args:
        location_ref (str | Unset):
        loc_id (str | Unset):
        service_type (str | Unset):
        serviceType (str | Unset):
        cpi_ref (str | Unset):
        tech_uplift (bool | Unset):
        term_length (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BandwidthProductSKUs | Error
     """


    return (await asyncio_detailed(
        client=client,
location_ref=location_ref,
loc_id=loc_id,
service_type=service_type,
serviceType=serviceType,
cpi_ref=cpi_ref,
tech_uplift=tech_uplift,
term_length=term_length,

    )).parsed
