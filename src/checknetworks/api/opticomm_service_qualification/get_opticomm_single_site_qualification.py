from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_carrier_error import OpticommCarrierError
from ...models.opticomm_site_qualification import OpticommSiteQualification
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    opc_id: str,
    *,
    customer_authority_date: datetime.date | Unset = UNSET,
    product_availability: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_customer_authority_date: str | Unset = UNSET
    if not isinstance(customer_authority_date, Unset):
        json_customer_authority_date = customer_authority_date.isoformat()
    params["customerAuthorityDate"] = json_customer_authority_date

    params["productAvailability"] = product_availability


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/singleSiteQualification/{opc_id}".format(opc_id=quote(str(opc_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Error | OpticommCarrierError | OpticommSiteQualification | None:
    if response.status_code == 200:
        response_200 = OpticommSiteQualification.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        def _parse_response_400(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = Error.from_dict(data)



                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = OpticommCarrierError.from_dict(data)



            return response_400_type_1

        response_400 = _parse_response_400(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Error | OpticommCarrierError | OpticommSiteQualification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    opc_id: str,
    *,
    client: AuthenticatedClient,
    customer_authority_date: datetime.date | Unset = UNSET,
    product_availability: bool | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommSiteQualification]:
    """ Single Site Qualification

     >**Required Scope(s):** data:read

    Qualifies an Opticomm property for service. The answer is the carrier's
    own `SiteQualification` document. It has the serviceability status and
    class, access technology, NTD and port inventory, and applicable
    charges. With `productAvailability=true`, it also has the bandwidth
    products offered at the premises.

    We serve it from our qualification cache, which is fresh until 01:00
    Sydney the next day. A request with `customerAuthorityDate` is a
    transfer qualification, and the carrier's answer depends on it. We
    always answer it live. We never serve it from the cache or write it
    over the cache.

    Args:
        opc_id (str):
        customer_authority_date (datetime.date | Unset):
        product_availability (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommSiteQualification]
     """


    kwargs = _get_kwargs(
        opc_id=opc_id,
customer_authority_date=customer_authority_date,
product_availability=product_availability,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    opc_id: str,
    *,
    client: AuthenticatedClient,
    customer_authority_date: datetime.date | Unset = UNSET,
    product_availability: bool | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommSiteQualification | None:
    """ Single Site Qualification

     >**Required Scope(s):** data:read

    Qualifies an Opticomm property for service. The answer is the carrier's
    own `SiteQualification` document. It has the serviceability status and
    class, access technology, NTD and port inventory, and applicable
    charges. With `productAvailability=true`, it also has the bandwidth
    products offered at the premises.

    We serve it from our qualification cache, which is fresh until 01:00
    Sydney the next day. A request with `customerAuthorityDate` is a
    transfer qualification, and the carrier's answer depends on it. We
    always answer it live. We never serve it from the cache or write it
    over the cache.

    Args:
        opc_id (str):
        customer_authority_date (datetime.date | Unset):
        product_availability (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommSiteQualification
     """


    return sync_detailed(
        opc_id=opc_id,
client=client,
customer_authority_date=customer_authority_date,
product_availability=product_availability,

    ).parsed

async def asyncio_detailed(
    opc_id: str,
    *,
    client: AuthenticatedClient,
    customer_authority_date: datetime.date | Unset = UNSET,
    product_availability: bool | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | OpticommSiteQualification]:
    """ Single Site Qualification

     >**Required Scope(s):** data:read

    Qualifies an Opticomm property for service. The answer is the carrier's
    own `SiteQualification` document. It has the serviceability status and
    class, access technology, NTD and port inventory, and applicable
    charges. With `productAvailability=true`, it also has the bandwidth
    products offered at the premises.

    We serve it from our qualification cache, which is fresh until 01:00
    Sydney the next day. A request with `customerAuthorityDate` is a
    transfer qualification, and the carrier's answer depends on it. We
    always answer it live. We never serve it from the cache or write it
    over the cache.

    Args:
        opc_id (str):
        customer_authority_date (datetime.date | Unset):
        product_availability (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | OpticommSiteQualification]
     """


    kwargs = _get_kwargs(
        opc_id=opc_id,
customer_authority_date=customer_authority_date,
product_availability=product_availability,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    opc_id: str,
    *,
    client: AuthenticatedClient,
    customer_authority_date: datetime.date | Unset = UNSET,
    product_availability: bool | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | OpticommSiteQualification | None:
    """ Single Site Qualification

     >**Required Scope(s):** data:read

    Qualifies an Opticomm property for service. The answer is the carrier's
    own `SiteQualification` document. It has the serviceability status and
    class, access technology, NTD and port inventory, and applicable
    charges. With `productAvailability=true`, it also has the bandwidth
    products offered at the premises.

    We serve it from our qualification cache, which is fresh until 01:00
    Sydney the next day. A request with `customerAuthorityDate` is a
    transfer qualification, and the carrier's answer depends on it. We
    always answer it live. We never serve it from the cache or write it
    over the cache.

    Args:
        opc_id (str):
        customer_authority_date (datetime.date | Unset):
        product_availability (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | OpticommSiteQualification
     """


    return (await asyncio_detailed(
        opc_id=opc_id,
client=client,
customer_authority_date=customer_authority_date,
product_availability=product_availability,

    )).parsed
