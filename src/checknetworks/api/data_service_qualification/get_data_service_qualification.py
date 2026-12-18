from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_qualification_response_200 import GetDataServiceQualificationResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    loc_id: str,
    *,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["serviceRef"] = service_ref

    json_customer_authority_date: str | Unset
    if isinstance(customer_authority_date, Unset):
        json_customer_authority_date = UNSET
    elif isinstance(customer_authority_date, datetime.date):
        json_customer_authority_date = customer_authority_date.isoformat()
    else:
        json_customer_authority_date = customer_authority_date.isoformat()

    params["customerAuthorityDate"] = json_customer_authority_date

    params["potsInterconnect"] = pots_interconnect


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/sq/{loc_id}".format(loc_id=quote(str(loc_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceQualificationResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceQualificationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceQualificationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,

) -> Response[Error | GetDataServiceQualificationResponse200]:
    """ Qualify a premises on whichever network serves it

     Returns one carrier-neutral qualification document. An NBN Location ID runs the NBN single-site
    qualification plus an Enterprise Ethernet check. An Opticomm Property ID runs the Opticomm
    qualification. Where the premises also has an NBN footprint, it runs the Enterprise Ethernet check
    against that footprint too. The carrier-shape endpoints under /nbn/service_qualification and
    /opticomm/service_qualification stay available for the fuller per-carrier documents.

    A key that also holds `billing:read` gets your price on each of the `availablePlans`, so you can
    show what a site can have and what it costs from this one call.

    The Service Transfer parameters apply to NBN locations only. Sending either with an Opticomm
    Property ID is rejected with a 422 naming the field.

    Args:
        loc_id (str):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        pots_interconnect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceQualificationResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
pots_interconnect=pots_interconnect,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    loc_id: str,
    *,
    client: AuthenticatedClient,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,

) -> Error | GetDataServiceQualificationResponse200 | None:
    """ Qualify a premises on whichever network serves it

     Returns one carrier-neutral qualification document. An NBN Location ID runs the NBN single-site
    qualification plus an Enterprise Ethernet check. An Opticomm Property ID runs the Opticomm
    qualification. Where the premises also has an NBN footprint, it runs the Enterprise Ethernet check
    against that footprint too. The carrier-shape endpoints under /nbn/service_qualification and
    /opticomm/service_qualification stay available for the fuller per-carrier documents.

    A key that also holds `billing:read` gets your price on each of the `availablePlans`, so you can
    show what a site can have and what it costs from this one call.

    The Service Transfer parameters apply to NBN locations only. Sending either with an Opticomm
    Property ID is rejected with a 422 naming the field.

    Args:
        loc_id (str):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        pots_interconnect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceQualificationResponse200
     """


    return sync_detailed(
        loc_id=loc_id,
client=client,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
pots_interconnect=pots_interconnect,

    ).parsed

async def asyncio_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,

) -> Response[Error | GetDataServiceQualificationResponse200]:
    """ Qualify a premises on whichever network serves it

     Returns one carrier-neutral qualification document. An NBN Location ID runs the NBN single-site
    qualification plus an Enterprise Ethernet check. An Opticomm Property ID runs the Opticomm
    qualification. Where the premises also has an NBN footprint, it runs the Enterprise Ethernet check
    against that footprint too. The carrier-shape endpoints under /nbn/service_qualification and
    /opticomm/service_qualification stay available for the fuller per-carrier documents.

    A key that also holds `billing:read` gets your price on each of the `availablePlans`, so you can
    show what a site can have and what it costs from this one call.

    The Service Transfer parameters apply to NBN locations only. Sending either with an Opticomm
    Property ID is rejected with a 422 naming the field.

    Args:
        loc_id (str):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        pots_interconnect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceQualificationResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
pots_interconnect=pots_interconnect,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    loc_id: str,
    *,
    client: AuthenticatedClient,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,

) -> Error | GetDataServiceQualificationResponse200 | None:
    """ Qualify a premises on whichever network serves it

     Returns one carrier-neutral qualification document. An NBN Location ID runs the NBN single-site
    qualification plus an Enterprise Ethernet check. An Opticomm Property ID runs the Opticomm
    qualification. Where the premises also has an NBN footprint, it runs the Enterprise Ethernet check
    against that footprint too. The carrier-shape endpoints under /nbn/service_qualification and
    /opticomm/service_qualification stay available for the fuller per-carrier documents.

    A key that also holds `billing:read` gets your price on each of the `availablePlans`, so you can
    show what a site can have and what it costs from this one call.

    The Service Transfer parameters apply to NBN locations only. Sending either with an Opticomm
    Property ID is rejected with a 422 naming the field.

    Args:
        loc_id (str):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        pots_interconnect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceQualificationResponse200
     """


    return (await asyncio_detailed(
        loc_id=loc_id,
client=client,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
pots_interconnect=pots_interconnect,

    )).parsed
